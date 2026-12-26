"""The current feature extractors for sound: audio_events.py with the rules kept from the trials since.

Importing this module changes audio_events (A) for good: A.sources, A.TOL, A.PERCENT, A.kind_of and A.values.
  readings(H)              every source read 20 ms at a time, with the Tone of each band and the Pitch step by step
  own(H, by_band=False)    for every source its per-Feature events
  rebuilt(fe)              readings made from one source's events alone, in the shape A.generate takes
  made(F, dur, use)        sound made from the events of every source
  from_switch_on(lr)       a recording with faint noise in front, so it is heard from the moment the ear is on

The rules this module adds to audio_events.py:
  1. A source goes on for as long as audible sound continues at its place, and not only inside the span of
     its own starts; a source still inside its own starts comes before one that only goes on.
  2. Every band has a Tone: the frequency of its strongest steady tone, read over K / (band width) seconds,
     emitted only where it holds at least half the band's power; with it goes the share it holds.
  3. The Pitch is read at every 5 ms step over four of its own periods, with every ear channel first moved
     earlier by the time the ear holds it back; a 20 ms reading has a Pitch if half its steps have one.
  4. A Pitch that stands more than 20% from both neighbors for one step, while they agree, takes their value.
  5. The Pitch's events are made from its value at every 5 ms step, not one value per 20 ms reading.
  6. The share of each band that follows the Pitch is followed to a tenth (tolerance 0.09).
  7. Where a source has no Pitch, each band's level is read at every 5 ms step over a stretch of
     1 / (band width) seconds (5 to 20 ms); where it has one, from its 20 ms readings.
  8. Sound is made with the tone-and-noise mix of each band checked by listening: the share that follows
     is taken as a part of what a band made wholly from the tone reads when heard again.
  9. A band with a Tone, in a reading without a Pitch, is made partly from a tone at that frequency; where
     two sources hold a Tone in the same band at once, the louder one is made a tone.
 10. A reading without a Pitch within 30 ms of one with a Pitch is given that Pitch with no band following
     it, so the tone keeps running and the ear's slow low channels do not dip where it takes over.
"""
import copy
from types import SimpleNamespace

import numpy as np
from scipy import ndimage as ndi
from scipy import signal

import audio_events as A
import make_audio_examples as M

FS, SPS, NB, NCH = M.FS, M.SPS, A.N_BANDS, M.N_CH

# ---------- hand-set numbers ----------
TONE_K = 25.0              # a band is heard for TONE_K / (its width in Hz) seconds before its Tone is read
TONE_T_MAX = 1.0           # ... but never longer than this many seconds (and never under one 20 ms reading)
TONE_HELD = 0.9            # the source must hold the band in this share of those steps for a Tone
TONE_SHARE = 0.5           # a Tone is emitted only where its line holds this share of the band's power
TONE_PAD = 4               # the band's sound is padded to this many times its length before its spectrum is taken
TONE_LINE = 2              # half the width of one steady tone's line, in bins of the unpadded spectrum
TONE_ALL = 0.99            # a Tone holding more than this share of its band leaves no noise in it
TONE_SHARE_UNKNOWN = 0.75  # the share given to a Tone whose share is not known
PERIODS = 4.0              # the Pitch is read over this many of its own periods
PITCH_FMIN, PITCH_FMAX = 60.0, 1300.0   # the lowest and highest Pitch tried, in Hz
UNDER_HZ = 50.0            # the level under the wave is taken away by a high-pass filter at this frequency
PITCH_RUN_IN = 480         # samples of sound before a source the Pitch's filters run over first (30 ms)
PITCH_MIN_LAGS = 4         # no Pitch is read until the source has sounded for this many delays
PICK_LOW = 0.3             # the first slope down from "no delay at all" ends where the comparison falls under this
PICK_NEAR_BEST = 0.9       # the first peak this close to the best is taken, not a later multiple of it
PITCH_MIN_STRENGTH = 0.5   # a Pitch needs this much of the sound to repeat
PITCH_KEPT_MIN = 1e-3      # a channel the nerve follows less than this share of says nothing about the Pitch
LATE_EXTRA = 5             # samples added to each channel's hold-back for the smoothing (a third of a ms)
LONE_JUMP = 1.2            # a lone step this far (ratio) from both neighbors is an error of the reading
PITCH_STEPS_SHARE = 0.5    # a 20 ms reading has a Pitch if this share of its steps have one
FOLLOWS_TOL = 0.09         # the share of a band that follows the Pitch is followed to a tenth
LISTEN_MIN_TOP = 0.05      # the least a band made wholly from the tone may read as following, heard again
KEEP_RUNNING_REACH = 6     # 5 ms steps (30 ms) over which a reading without a Pitch keeps the tone running
SWITCH_ON_LEVEL = 0.001    # level of the faint noise put in front of a recording
SWITCH_ON_SEED = 42        # seed of that noise
# How many 5 ms steps each band's level is read over where a source has no Pitch: 1 / (band width) seconds,
# at least one step and at most one 20 ms reading.
STRETCH = np.clip(np.ceil(1.0 / np.diff(A.BAND_EDGES) / A.STEP - 1e-9), 1, A.GRID).astype(int)

LAGS = np.arange(int(FS / PITCH_FMAX), int(FS / PITCH_FMIN) + 1)
UNDER = signal.butter(2, UNDER_HZ, "highpass", fs=FS, output="sos")
NOWHERE = dict({k: 0.0 for k in A.PLACE}, direction_by_band=[])
# How long each channel of the ear holds a sound back, in samples: the middle of its answer to a click.
_CLICK = M.ear(np.concatenate([[1.0], np.zeros(FS // 4 - 1)])) ** 2
LATE = np.round((_CLICK * np.arange(_CLICK.shape[1])).sum(1) / _CLICK.sum(1)).astype(int) + LATE_EXTRA


# ---------- rule 1: a source goes on while sound continues at its place ----------
def sources_going_on(H):
    """audio_events.sources with rule 1 (the lines marked "goes on").  Every number is that function's own."""
    C, S = H.E.shape
    info = []
    for u in H.units:
        steps = np.nonzero(u["mask"].any(0))[0]
        s1 = min(u["start"] + 16, steps[-1] + 1)
        own = np.stack([M.new_power(H.P[k], u, u["clear"]) for k in (0, 1)])
        p = A.place(H, own, u["clear"], u["start"], max(s1, u["start"] + 2), step_us=5.0)
        info.append((p[0] if p and p[1] >= A.PLACE_AGREE else None, int(steps[-1])))
    out = []
    for j, (td, last) in enumerate(info):
        s0 = H.units[j]["start"]
        near = [src for src in out if td is not None and src["td"] is not None and src["last"] >= s0 - A.MERGE
                and abs(td - src["td"]) <= A.SAME_PLACE_US]
        if near:
            home = min(near, key=lambda src: abs(td - src["td"]))
            home["units"].append(j)
            home["last"] = max(home["last"], last)
        else:
            out.append({"units": [j], "td": td, "last": last})
    taken = np.zeros((C, S), bool)
    for u in H.units:
        taken |= u["mask"]
    free = (H.E > M.FLOOR_DB) & (H.E >= ndi.maximum_filter(H.E, (17, 1)) - M.SKIRT_DB) & ~taken
    Pm = H.P.mean(0)
    for src in out:
        steps = np.nonzero(np.any([H.units[j]["mask"] for j in src["units"]], axis=(0, 1)))[0]
        src["span"], src["extra"] = (int(steps[0]), int(steps[-1]) + 1), np.zeros((C, S), bool)
        src["starts_end"] = src["span"][1]             # goes on: where the span of its own starts ends
    for s0 in range(0, S - 7, 8):
        chans = np.nonzero(free[:, s0:s0 + 8].any(1))[0]
        act = [src for src in out if src["td"] is not None and src["span"][0] < s0 + 8 and src["span"][1] >= s0]      # goes on: >=
        if len(chans) == 0 or not act:
            continue
        w = np.zeros(C)
        w[chans] = Pm[chans, s0:s0 + 8].mean(1)
        _, _, rows, shifts, _ = M.between_ears(H.bands, w, s0 * SPS, (s0 + 8) * SPS, None, step_us=10.0)
        for c in chans:
            td = shifts[int(np.argmax(rows[c]))]
            here = [src for src in act if abs(td - src["td"]) <= A.SAME_PLACE_US]
            if here:                                   # goes on: one still inside its own starts comes first
                home = min(here, key=lambda src: (src["starts_end"] <= s0, abs(td - src["td"])))
                lo = max(s0, home["span"][0])
                home["extra"][c, lo:s0 + 8] |= free[c, lo:s0 + 8]
                home["span"] = (home["span"][0], max(home["span"][1], s0 + 8))         # goes on
    for src in out:
        own, held, under = np.zeros((C, S), bool), np.zeros((C, S), bool), np.zeros((C, S))
        for j in src["units"]:
            u = H.units[j]
            for c in np.nonzero(u["mask"].any(1))[0]:
                t = np.nonzero(u["mask"][c])[0]
                if t[0] > 0 and held[c, t[0] - 1]:
                    was = under[c, t[0] - 1]
                else:
                    was = 10 ** ((u["old"][c, t[0]] - 93.0) / 10) if u["old"][c, t[0]] > M.FLOOR_DB else 0.0
                under[c, t], held[c, t] = was, True
            later = np.zeros((C, S), bool)
            for k in range(j + 1, len(H.units)):
                if k not in src["units"]:
                    later |= H.units[k]["mask"]
            own |= u["mask"] & ~later
        own, held = own | src["extra"], held | src["extra"]
        steps = np.nonzero(own.any(0))[0]
        covered = held & ~own
        for k in range(1, 7):
            covered[:, k:] |= (held & ~own)[:, :-k]
        src.update(own=own, power=np.maximum(H.P - under[None], 0) * own[None], covered=covered, clean=~covered.any(0),
                   start=int(steps[0]) if len(steps) else 0, stop=int(steps[-1]) + 1 if len(steps) else 0)
    return [src for src in out if src["stop"] > src["start"]]


# ---------- rule 2: the Tone of each band, a Feature like the others ----------
_kind_of, _values = A.kind_of, A.values


def _tone_values(rec):
    v = _values(rec)
    v.update({"tone_%d" % (b + 1): x for b, x in enumerate(rec["channels"].get("tones", [])) if x is not None})
    v.update({"tone_share_%d" % (b + 1): x for b, x in enumerate(rec["channels"].get("tone_shares", [])) if x is not None})
    return v


A.sources = sources_going_on
A.TOL["tone"], A.TOL["tone_share"] = A.TOL["pitch"], A.TOL["follows"]     # followed by ratio with the Pitch's tolerance
A.PERCENT = A.PERCENT + ("tone",)
A.kind_of = lambda name: "tone_share" if name.startswith("tone_share_") else "tone" if name.startswith("tone_") else _kind_of(name)
A.values = _tone_values

TONE_STEPS = np.clip(np.ceil(TONE_K / np.diff(A.BAND_EDGES) / A.STEP), A.GRID, int(round(TONE_T_MAX / A.STEP))).astype(int)


def band_tones(H, src, s0, s1):
    """For each band the frequency of its strongest steady tone, or None; and the share of the band's power in it."""
    tone, share = [None] * NB, [None] * NB
    own = src["own"]
    for b in range(NB):
        chans = np.nonzero(A.BAND_OF == b)[0]
        if not own[chans, s0:s1].any():
            continue
        sa = s1 - TONE_STEPS[b]
        if sa < src["start"] or own[chans, sa:s1].any(0).mean() < TONE_HELD:     # not heard long enough to tell a tone from noise
            continue
        x = H.bands[:, chans, sa * SPS:s1 * SPS] * np.repeat(own[chans, sa:s1], SPS, axis=1)[None]
        n = x.shape[-1]
        nfft = 1 << int(np.ceil(np.log2(TONE_PAD * n)))
        P = (np.abs(np.fft.rfft(x * np.hanning(n), nfft, axis=-1)) ** 2).sum((0, 1))      # both microphones, all the band's channels
        f = np.fft.rfftfreq(nfft, 1 / FS)
        h = int(round(TONE_LINE * nfft / n))
        lo, hi = int(np.searchsorted(f, A.BAND_EDGES[b])), int(np.searchsorted(f, A.BAND_EDGES[b + 1]))
        k = lo + int(np.argmax(P[lo:hi]))
        if P[k] < P[k - 1] or P[k] < P[k + 1]:         # the strongest line lies in the next band, not in this one
            continue
        share[b] = float(P[max(k - h, 0):k + h + 1].sum() / (P[max(lo - h, 0):hi + h].sum() + 1e-30))
        if share[b] >= TONE_SHARE:
            a, m, c = np.log(P[k - 1:k + 2] + 1e-30)
            tone[b] = round(float(f[k] + 0.5 * (a - c) / (a - 2 * m + c + 1e-30) * (f[1] - f[0])), 1)
    return tone, share


def with_tones(H, S):
    """The readings of every source, each with the Tone of each of its bands and the share it holds."""
    out = []
    for s in S:
        src = H.sources[s["_source"]]
        recs = copy.deepcopy(s["stretches"])
        for r in recs:
            s0 = int(round(r["time"] / A.STEP))
            tones, shares = band_tones(H, src, s0, s0 + int(round(r["_len"] / A.STEP)))
            r["channels"]["tones"] = tones
            r["channels"]["tone_shares"] = [round(v, 2) if t is not None else None for t, v in zip(tones, shares)]
        out.append(dict(s, stretches=recs))
    return out


# ---------- rules 3 and 4: the Pitch over its own periods, step by step ----------
def pick(total, lags):
    """The first clear peak of the summed comparison: (index, delay in samples, height) or None."""
    low = np.nonzero(total < PICK_LOW)[0]
    if len(low) == 0 or low[0] >= len(total) - 2:
        return None
    best = total[low[0]:].max()
    k = low[0] + int(np.argmax(total[low[0]:]))
    for j in range(low[0] + 1, len(total) - 1):
        if total[j] >= PICK_NEAR_BEST * best and total[j] >= total[j - 1] and total[j] >= total[j + 1]:
            k = j
            break
    a, b, c = total[k - 1], total[k], total[min(k + 1, len(total) - 1)]
    return k, lags[k] + (0.5 * (a - c) / (a - 2 * b + c) if abs(a - 2 * b + c) > 1e-12 else 0.0), float(np.clip(b, 0.0, 1.0))


def read_pitch(H, src, lone=False):
    """One source at every 5 ms step it spans: (Pitch in Hz or 0, how much of the sound repeats, and for each
    channel how much of what the nerve can follow of it repeats at that Pitch).  Each delay is compared over
    PERIODS times itself, with every channel moved earlier by the time the ear holds it back.  With `lone`, rule 4."""
    a, b = src["start"], src["stop"]
    S, n_all = b - a, (b - a) * SPS
    chans = np.nonzero(src["own"][:, a:b].any(1))[0]
    pitch, strength, at = np.zeros(S), np.zeros(S), np.zeros((NCH, S))
    if len(chans) == 0:
        return pitch, strength, at
    pad, more = min(a * SPS, PITCH_RUN_IN), int(LATE.max())
    raw = np.maximum(H.bands[:, chans, a * SPS - pad:b * SPS + more], 0)
    raw = np.concatenate([raw, np.zeros(raw.shape[:2] + (pad + n_all + more - raw.shape[2],))], -1)
    fine = signal.sosfilt(UNDER, signal.sosfilt(M._FOLLOW, raw, axis=-1), axis=-1)[..., pad:]
    raw = signal.sosfilt(UNDER, raw, axis=-1)[..., pad:]
    g = np.repeat(src["own"][chans, a:b], SPS, axis=1)
    g = np.concatenate([g, np.zeros((len(chans), more))], -1)[None]
    x, y = (np.stack([v[:, i, d:d + n_all] for i, d in enumerate(LATE[chans])], 1) for v in (fine * g, raw * g))
    zero = np.zeros(x.shape[:2] + (1,))
    e, ex = (np.concatenate([zero, np.cumsum(v ** 2, -1)], -1) for v in (y, x))
    mid = np.arange(S) * SPS + SPS // 2
    span = np.round(PERIODS * LAGS).astype(int)
    nv = int((span <= n_all).sum())                    # the source has not sounded long enough for the longer delays
    if nv < PITCH_MIN_LAGS:
        return pitch, strength, at
    R = np.zeros((len(chans), S, nv), np.float32)
    for i in range(nv):
        L, n = int(LAGS[i]), int(span[i])
        cp = np.concatenate([zero, np.cumsum(x[..., :-L] * x[..., L:], -1)], -1)
        lo = np.clip(mid - n // 2, 0, n_all - n)
        hi = lo + n
        den = np.sqrt((e[..., hi - L] - e[..., lo]) * (e[..., hi] - e[..., lo + L]))
        R[:, :, i] = ((cp[..., hi - L] - cp[..., lo]) / (den + 1e-12)).mean(0)
    pw = src["power"].mean(0)[chans, a:b]
    for s in range(S):
        r0 = (s // A.GRID) * A.GRID                    # the channels weigh as in the 20 ms reading the step lies in
        w = pw[:, r0:r0 + A.GRID].mean(1)
        if w.sum() <= 0:
            continue
        got = pick((R[:, s] * w[:, None]).sum(0) / w.sum(), LAGS[:nv])
        if got is None:
            continue
        k, lag, strength[s] = got
        pitch[s] = FS / lag
        n = int(span[k])
        lo = int(np.clip(mid[s] - n // 2, 0, n_all - n))
        kept = (ex[..., lo + n] - ex[..., lo]) / (e[..., lo + n] - e[..., lo] + 1e-12)      # how much of each channel the nerve can follow
        at[chans, s] = (R[:, s, k][None] / (kept + 1e-12) * (kept > PITCH_KEPT_MIN)).mean(0)
    pitch[strength < PITCH_MIN_STRENGTH] = 0.0
    if lone:
        far = lambda a, b: abs(np.log2(a / b)) > np.log2(LONE_JUMP)
        for s in range(1, S - 1):
            a, b, c = pitch[s - 1], pitch[s], pitch[s + 1]
            if a > 0 and b > 0 and c > 0 and far(b, a) and far(b, c) and not far(a, c):
                pitch[s] = np.sqrt(a * c)
    return pitch, strength, at


def with_new_pitch(H, S):
    """The readings with the Pitch read step by step: a reading with a Pitch holds one value for each 5 ms step
    until the next reading.  Harmonicity and the share of each band that follows the Pitch come from the same reading."""
    out = []
    for s in S:
        src = H.sources[s["_source"]]
        p, strength, at = read_pitch(H, src, lone=True)
        pw = src["power"].mean(0)
        recs = copy.deepcopy(s["stretches"])
        for i, r in enumerate(recs):
            ch = r["channels"]
            s0 = int(round(r["time"] / A.STEP))
            n = int(round(r["_len"] / A.STEP))
            s1 = int(round((recs[i + 1]["time"] if i + 1 < len(recs) else s["stop"]) / A.STEP))
            a = s0 - src["start"]
            mine, on = p[a:a + n], np.nonzero(p[a:a + n] > 0)[0]
            ch["harmonicity"] = round(float(strength[a:a + n].mean()), 2)
            ch.pop("pitch", None)
            ch.pop("follows", None)
            if len(on) >= PITCH_STEPS_SHARE * len(mine) and len(mine) > 0:
                near = on[np.abs(np.arange(s1 - s0)[:, None] - on[None]).argmin(1)]
                ch["pitch"] = mine[near]
                w = pw[:, s0:s0 + n].mean(1)
                fb = A.band_sum(at[:, a:a + n][:, on].mean(1) * w) / (A.band_sum(w) + 1e-30)
                ch["follows"] = [round(float(np.clip(v, 0, 1)), 1) if lev is not None else None for v, lev in zip(fb, ch["bands"])]
        out.append(dict(s, stretches=recs))
    return out


def readings(H):
    """The 20 ms readings of every source, with the Tone of each band and the Pitch read step by step."""
    return with_new_pitch(H, with_tones(H, A.follow(H)))


# ---------- rules 5 to 7: the events ----------
def step_bands(src):
    """The level of each band at every 5 ms step of a source, read over the band's own stretch, in dB; nan where silent."""
    wb = A.band_sum(src["power"].mean(0)[:, src["start"]:src["stop"]])
    wb = np.stack([ndi.uniform_filter1d(wb[b], int(n), mode="nearest") for b, n in enumerate(STRETCH)])
    lev = np.round(M.db(wb) + 93.0)
    lev[wb <= 10 ** ((M.FLOOR_DB - 93.0) / 10)] = np.nan
    return lev


def events(s, src, by_band, how=A.ramps, scale=1.0):
    """Each Feature's events for one source.  With by_band a band, and what is read from that band alone, is judged
    in every reading in which no later sound has taken one of its own cells.  `how` and `scale` are those of
    A.feature_events: moves and holds, holds only, or every reading as it is; and a factor on every tolerance."""
    recs = copy.deepcopy(s["stretches"])
    for r in recs:
        r["channels"].pop("pitch", None)               # the Pitch's events are made step by step below
    sound = dict(s, stretches=recs)
    fe = A.feature_events(sound, how, scale)
    if by_band:
        for b in range(NB):
            rows = A.BAND_OF == b
            part = A.feature_events(dict(sound, stretches=[
                dict(r, _clean=not src["covered"][rows, int(round(r["time"] / A.STEP)):int(round(r["time"] / A.STEP)) + A.GRID].any())
                for r in recs]), how, scale)["features"]
            for name in ("follows_%d", "direction_band_%d", "tone_%d", "tone_share_%d"):
                if name % (b + 1) in part:
                    fe["features"][name % (b + 1)] = part[name % (b + 1)]
    # rule 5: the Pitch's events from its value at every 5 ms step
    fake = []
    for r in s["stretches"]:
        s0, p = int(round(r["time"] / A.STEP)), r["channels"].get("pitch")
        for j in range(int(round(r["_len"] / A.STEP))):
            ch = {"bands": []} if p is None else {"bands": [], "pitch": round(float(p[j]), 1)}
            fake.append({"time": round((s0 + j) * A.STEP, 3), "channels": ch, "locus": NOWHERE, "_clean": r["_clean"]})
    got = A.feature_events({"stretches": fake, "start": s["start"], "stop": s["stop"]}, how, scale)["features"].get("pitch")
    if got:
        fe["features"]["pitch"] = got
    # rule 7: every band's level at every 5 ms step where there is no Pitch, from its 20 ms readings where there is
    lev, a = step_bands(src), src["start"]
    for r in s["stretches"]:
        if "pitch" in r["channels"]:
            i = int(round(r["time"] / A.STEP)) - a
            lev[:, i:i + int(round(r["_len"] / A.STEP))] = np.array([np.nan if v is None else v for v in r["channels"]["bands"]])[:, None]
    for b in range(NB):
        rows, name = A.BAND_OF == b, "band_%d" % (b + 1)
        fake = [{"time": round((a + i) * A.STEP, 3), "locus": NOWHERE,
                 "channels": {"bands": [None] * b + [None if np.isnan(v) else int(v)]},
                 "_clean": (not src["covered"][rows, a + i].any()) if by_band else bool(src["clean"][a + i])} for i, v in enumerate(lev[b])]
        got = A.feature_events({"stretches": fake, "start": s["start"], "stop": s["stop"]}, how, scale)["features"].get(name)
        fe["features"].pop(name, None)
        if got:
            fe["features"][name] = got
    return fe


def own(H, by_band=False, how=A.ramps, scale=1.0):
    """For every source its per-Feature events (rule 6: the share that follows the Pitch followed to a tenth)."""
    R = readings(H)
    was, A.TOL["follows"] = A.TOL["follows"], FOLLOWS_TOL
    try:
        return [events(s, H.sources[s["_source"]], by_band, how, scale) for s in R]
    finally:
        A.TOL["follows"] = was


# ---------- making sound back from the events ----------
def series(items, n, log=False):
    """A Feature's value at every 5 ms step from its events; nan where it is absent."""
    out = np.full(n, np.nan)
    for it in items:
        i0 = int(np.ceil(it["time"] / A.STEP - 1e-6))
        i1 = min(int(np.ceil((it["time"] + it["duration"]) / A.STEP - 1e-6)), n)
        if i1 > i0:
            f = (np.arange(i0, i1) * A.STEP - it["time"]) / it["duration"] if it["duration"] else 0.0
            out[i0:i1] = it["from"] * (it["to"] / it["from"]) ** f if log else it["from"] + (it["to"] - it["from"]) * f
    return out


def rebuilt(fe):
    """Readings made from one source's events alone, in the shape A.generate takes: 5 ms long where the source has
    no Pitch, and up to 20 ms long where it has one, with the Pitch given step by step."""
    a, b = int(round(fe["start"] / A.STEP)), int(np.ceil(fe["stop"] / A.STEP - 1e-6))
    v = {k: series(items, b, A.kind_of(k) in A.PERCENT) for k, items in fe["features"].items()}
    at = lambda k, s: None if k not in v or np.isnan(v[k][s]) else float(v[k][s])
    row = lambda stem, s: [at("%s_%d" % (stem, i + 1), s) for i in range(NB)]
    recs, s = [], a
    while s < b:
        voiced = at("pitch", s) is not None
        e = s + 1
        while voiced and e < b and e - s < A.GRID and at("pitch", e) is not None:
            e += 1
        if voiced and e < b and at("pitch", e) is not None and (e + 1 == b or at("pitch", e + 1) is None):
            e += 1                                     # a lone last step with a Pitch joins the reading before it
        ch = {k: at(k, s) for k in A.SCALARS if k != "pitch" and at(k, s) is not None}
        ch.setdefault("harmonicity", 0.0)
        levels = np.array([[np.nan if x is None else x for x in row("band", i)] for i in range(s, e)])
        ch["bands"] = [None if np.isnan(levels[:, i]).all() else float(np.nanmean(levels[:, i])) for i in range(NB)]
        if voiced:
            ch["pitch"], ch["follows"] = np.array([at("pitch", i) for i in range(s, e)]), row("follows", s)
        ch["tones"], ch["tone_shares"] = row("tone", s), row("tone_share", s)
        lo = {k: at(k, s) or 0.0 for k in A.PLACE}
        lo["direction_by_band"] = row("direction_band", s)
        recs.append({"time": round(s * A.STEP, 3), "channels": ch, "locus": lo})
        s = e
    return {"stretches": recs, "stop": fe["stop"]}


def all_tone(found):
    """The same readings with every band of a reading that has a Pitch made wholly from the tone."""
    out = copy.deepcopy(found)
    for s in out:
        for r in s["stretches"]:
            ch = r["channels"]
            if "pitch" in ch:
                ch["harmonicity"], ch["follows"] = 1.0, [None if v is None else 1.0 for v in ch["bands"]]
    return out


def checked_by_listening(found, dur, use):
    """Rule 8: each source is made wholly from the tone and read again; the share that then follows, band by band
    over the whole source, is what a band with no noise reads, and the share called for is taken as a part of that."""
    out = []
    steps = int(round(dur * FS)) // SPS
    for one in found:
        cur = copy.deepcopy(one)
        recs = cur["stretches"]
        if not any("pitch" in r["channels"] for r in recs):
            out.append(cur)
            continue
        span = [(int(round(r["time"] / A.STEP)), min(int(round((recs[i + 1]["time"] if i + 1 < len(recs) else cur["stop"]) / A.STEP)), steps))
                for i, r in enumerate(recs)]
        mask = np.zeros((len(A.BAND_OF), steps), bool)
        for r, (s0, s1) in zip(recs, span):
            mask[np.isin(A.BAND_OF, [b for b, v in enumerate(r["channels"]["bands"]) if v is not None]), s0:s1] = True
        on = np.nonzero(mask.any(0))[0]
        bands, P = M.listen(A.generate(all_tone([cur]), dur, use))
        src = {"own": mask, "power": P * mask[None], "start": int(on[0]), "stop": int(on[-1]) + 1}
        at = read_pitch(SimpleNamespace(bands=bands), src)[2]
        pw, num, den = P.mean(0), np.zeros(NB), np.zeros(NB)
        for r, (s0, s1) in zip(recs, span):
            a0, a1 = max(s0 - src["start"], 0), min(s1 - src["start"], at.shape[1])
            if "pitch" in r["channels"] and s1 > s0 and a1 > a0:       # a reading with a Pitch and no band sounding can lie outside the source: it says nothing here
                w = pw[:, s0:s1].mean(1)
                num, den = num + A.band_sum(at[:, a0:a1].mean(1) * w), den + A.band_sum(w)
        top = np.clip(num / (den + 1e-30), LISTEN_MIN_TOP, 1.0)
        for r in recs:
            ch = r["channels"]
            if "pitch" in ch:
                ch["follows"] = [None if v is None else float(np.clip(v / top[b], 0.0, 1.0)) for b, v in enumerate(ch["follows"])]
        out.append(cur)
    return out


def uses_tone(ch, b):
    """A band is made from its Tone only in a reading without a Pitch: with one, its tones are the Pitch's overtones."""
    return ch.get("tones", [None] * NB)[b] is not None and ch["bands"][b] is not None and "pitch" not in ch


def split_tones(found, dur):
    """Rule 9: the sources without the bands made from a Tone, and for each band one more source that holds those
    tones.  Where two sources have a Tone in the same band at once, the louder one is made a tone."""
    S = int(round(dur * FS)) // SPS
    freq, lev, who = np.zeros((NB, S)), np.full((NB, S), -np.inf), np.full((NB, S), -1)
    main = [{"stretches": copy.deepcopy(s["stretches"]), "stop": s["stop"]} for s in found]
    wants, loci = [], []
    for i, s in enumerate(main):
        recs = s["stretches"]
        for j, r in enumerate(recs):
            a = int(round(r["time"] / A.STEP))
            e = min(int(round((recs[j + 1]["time"] if j + 1 < len(recs) else s["stop"]) / A.STEP)), S)
            for b in range(NB):
                if e > a and uses_tone(r["channels"], b):
                    wants.append((r["channels"]["bands"][b], i, j, b, a, e))
    for level, i, j, b, a, e in sorted(wants, reverse=True):
        if not np.isfinite(lev[b, a:e]).any():
            ch = main[i]["stretches"][j]["channels"]
            part = float(np.clip((ch.get("tone_shares") or [None] * NB)[b] or TONE_SHARE_UNKNOWN, 0.0, 1.0))
            freq[b, a:e], lev[b, a:e], who[b, a:e] = ch["tones"][b], level + 10 * np.log10(part), len(loci)
            loci.append(main[i]["stretches"][j]["locus"])
            ch["bands"] = [(None if part > TONE_ALL else v + 10 * np.log10(1 - part)) if k == b else v for k, v in enumerate(ch["bands"])]
    extra = []
    for b in range(NB):
        recs, s = [], 0
        while s < S:
            e = s + 1
            while e < S and freq[b, e] == freq[b, s] and lev[b, e] == lev[b, s] and who[b, e] == who[b, s]:
                e += 1
            if freq[b, s] > 0:
                recs.append({"time": round(s * A.STEP, 3), "locus": loci[who[b, s]],
                             "channels": {"bands": [lev[b, s] if k == b else None for k in range(NB)], "harmonicity": 1.0,
                                          "pitch": float(freq[b, s]), "follows": [1.0 if k == b else None for k in range(NB)]}})
            elif recs:                                 # the tone has stopped
                recs.append({"time": round(s * A.STEP, 3), "locus": recs[-1]["locus"], "channels": {"bands": [None] * NB, "harmonicity": 0.0}})
            s = e
        if recs:
            extra.append({"stretches": recs, "stop": dur})
    return main + extra


def tone_kept_running(found):
    """Rule 10."""
    out = copy.deepcopy(found)
    for src in out:
        recs = src["stretches"]
        when = [int(round(r["time"] / A.STEP)) for r in recs]
        has = [i for i, r in enumerate(recs) if "pitch" in r["channels"]]
        if not has:
            continue
        ends = {i: (float(np.atleast_1d(recs[i]["channels"]["pitch"])[0]), float(np.atleast_1d(recs[i]["channels"]["pitch"])[-1])) for i in has}
        hs = np.array(has)
        for i, r in enumerate(recs):
            if "pitch" in r["channels"]:
                continue
            j = int(hs[np.abs(np.array(when)[hs] - when[i]).argmin()])
            if abs(when[j] - when[i]) <= KEEP_RUNNING_REACH + (len(np.atleast_1d(recs[j]["channels"]["pitch"])) if j < i else 0):
                ch = r["channels"]
                ch["pitch"], ch["harmonicity"] = ends[j][0 if j > i else 1], 0.0
                ch["follows"] = [None if x is None else 0.0 for x in ch["bands"]]
    return out


def made(F, dur, use=A.OWN_MOVES):
    """Sound made from the events of every source.  With "bands" in `use`: rules 8 to 10, and Rise Time left out
    (every reading is already 5 ms long where there is no Pitch).  Without "bands" (a demo of a few Features
    alone): the readings as rebuilt, with Rise Time given to each source's first reading."""
    found = [rebuilt(fe) for fe in F]
    if "bands" not in use:
        for fe, x in zip(F, found):
            if fe.get("rise_time") is not None and x["stretches"]:
                x["stretches"][0]["channels"]["rise_time"] = fe["rise_time"]
        return A.generate(found, dur, use)
    u = tuple(k for k in use if k != "rise_time")
    return A.generate(tone_kept_running(split_tones(checked_by_listening(found, dur, u), dur)), dur, u)


def from_switch_on(lr, lead=0.2):
    """The recording with `lead` seconds of faint noise in front, so that it is heard from the moment the ear is on."""
    return np.concatenate([SWITCH_ON_LEVEL * np.random.default_rng(SWITCH_ON_SEED).standard_normal((2, int(lead * FS))), lr], 1)
