"""Hearing without ticks: each Feature of a sound emits its own events, and generators turn them back into sound.

Builds on the ear, the start rule and the two-microphone comparison of make_audio_examples.py.
  hear(lr)             the recording after the ear, with its sound units joined into sources by place
  follow(H)            every source read 20 ms at a time: the readings the Features' events are made from
  feature_events(x)    one source's Features, each as its own items: it held a value, or moved from x to y
  rebuilt(fe)          readings made from those items alone, in the shape generate() takes
  generate(x, s)       sound made from readings alone, one generator for each extracted value
Kept for comparison, the first build, in which every Feature of a source is cut at the same moments:
  extract(H)           for every source its stretches, cut at shared events; every Feature measured over the stretch
  transforms(x)        what changed from each stretch to the next, each change with how long the old value had held
Run this file for a self-check:  python3 audio_events.py
Needs numpy and scipy only."""
import numpy as np
from scipy import ndimage as ndi
from scipy import signal

import make_audio_examples as M

FS, SPS, N_CH = M.FS, M.SPS, M.N_CH
STEP = M.STEP_MS / 1000

MERGE = 4                 # happenings within 20 ms of each other are one event
N_BANDS = 18              # bands a third of an octave wide, 100 to 6,400 Hz
BAND_EDGES = 100.0 * 2 ** (np.arange(N_BANDS + 1) / 3)
BAND_HZ = np.sqrt(BAND_EDGES[:-1] * BAND_EDGES[1:])
BAND_OF = np.clip(np.searchsorted(BAND_EDGES, M.CF, "right") - 1, 0, N_BANDS - 1)      # which band each ear channel falls in
CHANGE_DB = 4.0           # the band pattern must move this much: 20 ms after against 20 ms before, RMS over sounding bands
CHANGE_K = 2.5            # ... and this many times its own quiet movement: the lower quarter of the last second
HARM_STEP = 0.2           # how much of the sound repeats (0..1) moving this far is an event, as is its crossing 0.5
PITCH_STEP = 0.09         # a Pitch that moves by 9 percent, about a semitone and a half, is an event
MOVE_US = 40.0            # so is a time difference between the microphones that moves this far
SAME_PLACE_US = 60.0      # a unit that starts this close in time difference to a sound still going on belongs to it
PLACE_AGREE = 0.3         # ... if the two microphones agree at least this well about where it is
# How far a value must move to count as changed.  Values in PERCENT are compared by ratio.
TOL = {"level": 1.0, "band": 3.0, "center": 0.06, "peak": 0.06, "pitch": 0.03, "spread": 0.1, "harmonicity": 0.1,
       "glide": 1.0, "follows": 0.3, "flutter_rate": 0.5, "flutter_depth": 0.05, "rise_time": 5.0,
       "direction": 4.0, "time_difference": 30.0, "level_difference": 1.0, "agreement": 0.1}
PERCENT = ("center", "peak", "pitch")
SCALARS = ("level", "center", "spread", "peak", "harmonicity", "pitch", "glide", "flutter_rate", "flutter_depth")
PLACE = ("direction", "time_difference", "level_difference", "agreement")


# ---------- the ear, units and sources ----------
def hear(lr, run_in=0.0):
    """A two-microphone recording after the ear, with its units and sources.  With run_in the first stretch
    of the recording is played backward in front of it, so that the ear has settled, and nothing may start
    there: sound already going on when a recording begins has no start."""
    n = int(run_in * FS)
    k = n // SPS
    if n:
        bands, P = M.listen(np.concatenate([lr[:, :n][:, ::-1], lr], 1))
        H = M.Heard.__new__(M.Heard)
        H.lr, H.bands, H.P = lr, bands[..., n:], P[..., k:]
        H.E = M.picture(H.P)
        H.units = [dict(u, mask=u["mask"][:, k:], old=u["old"][:, k:], clear=u["clear"][:, k:], start=u["start"] - k)
                   for u in M.units(M.picture(P), skip=k)]
        H.units = [u for u in H.units if u["mask"].any()]
    else:
        H = M.Heard(lr)
    H.sources = sources(H)
    return H


def gate(mask, s0, s1):
    """A sample-by-sample on-off value for the cells of `mask` between steps s0 and s1."""
    return np.repeat(mask[:, s0:s1], SPS, axis=1).astype(float)


def place(H, power, own, s0, s1, step_us=2.0):
    """Where the cells `own` of steps s0..s1 are between the two microphones.  Returns (time difference in
    microseconds, agreement 0..1, the comparison of every channel at every shift, the shifts) or None."""
    s1 = min(s1, s0 + 40)                              # 200 ms is plenty
    w = power[:, :, s0:s1].mean(0).mean(1)
    if w.sum() <= 0:
        return None
    td, _, rows, shifts, agr = M.between_ears(H.bands, w, s0 * SPS, s1 * SPS, gate(own, s0, s1), step_us=step_us)
    return td, agr, rows * w[:, None], shifts


def sources(H):
    """A unit that starts at the place of a sound still going on is that sound changing, not a new sound.
    Returns one dict per source: its units, the cells it owns, and the power in them that is its own."""
    C, S = H.E.shape
    info = []
    for u in H.units:
        steps = np.nonzero(u["mask"].any(0))[0]
        s1 = min(u["start"] + 16, steps[-1] + 1)       # placed by its first 80 ms
        own = np.stack([M.new_power(H.P[k], u, u["clear"]) for k in (0, 1)])
        p = place(H, own, u["clear"], u["start"], max(s1, u["start"] + 2), step_us=5.0)
        info.append((p[0] if p and p[1] >= PLACE_AGREE else None, int(steps[-1])))
    out = []
    for j, (td, last) in enumerate(info):
        s0 = H.units[j]["start"]
        near = [src for src in out if td is not None and src["td"] is not None and src["last"] >= s0 - MERGE
                and abs(td - src["td"]) <= SAME_PLACE_US]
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
    for s0 in range(0, S - 7, 8):                      # the second joining rule: audible cells that no start claimed go, 40 ms
        chans = np.nonzero(free[:, s0:s0 + 8].any(1))[0]   # at a time and channel by channel, to the sound going on at their place
        act = [src for src in out if src["td"] is not None and src["span"][0] < s0 + 8 and src["span"][1] > s0]
        if len(chans) == 0 or not act:
            continue
        w = np.zeros(C)
        w[chans] = Pm[chans, s0:s0 + 8].mean(1)
        _, _, rows, shifts, _ = M.between_ears(H.bands, w, s0 * SPS, (s0 + 8) * SPS, None, step_us=10.0)
        for c in chans:
            td = shifts[int(np.argmax(rows[c]))]
            home = min(act, key=lambda src: abs(td - src["td"]))
            if abs(td - home["td"]) <= SAME_PLACE_US:
                lo, hi = max(s0, home["span"][0]), min(s0 + 8, home["span"][1])
                home["extra"][c, lo:hi] |= free[c, lo:hi]
    for src in out:
        own, held, under = np.zeros((C, S), bool), np.zeros((C, S), bool), np.zeros((C, S))   # held: all its units' cells
        for j in src["units"]:
            u = H.units[j]
            for c in np.nonzero(u["mask"].any(1))[0]:
                t = np.nonzero(u["mask"][c])[0]
                if t[0] > 0 and held[c, t[0] - 1]:                 # the source already had this channel: nothing new lies under it
                    was = under[c, t[0] - 1]
                else:                                              # what the channel carried before the source rose in it
                    was = 10 ** ((u["old"][c, t[0]] - 93.0) / 10) if u["old"][c, t[0]] > M.FLOOR_DB else 0.0
                under[c, t], held[c, t] = was, True
            later = np.zeros((C, S), bool)                         # a later sound from elsewhere takes the cells it rises in
            for k in range(j + 1, len(H.units)):
                if k not in src["units"]:
                    later |= H.units[k]["mask"]
            own |= u["mask"] & ~later
        own, held = own | src["extra"], held | src["extra"]
        steps = np.nonzero(own.any(0))[0]
        covered = held & ~own                              # cells where a later sound from elsewhere lies over this one,
        for k in range(1, 7):                              # and the 30 ms after it has left, while it dies away
            covered[:, k:] |= (held & ~own)[:, :-k]
        src.update(own=own, power=np.maximum(H.P - under[None], 0) * own[None], covered=covered, clean=~covered.any(0),
                   start=int(steps[0]) if len(steps) else 0, stop=int(steps[-1]) + 1 if len(steps) else 0)
    return [src for src in out if src["stop"] > src["start"]]


# ---------- measuring ----------
def repeats(H, w, t0, t1, g, fmin=60.0, fmax=1300.0):
    """Repetition in the channels with weight w between samples t0 and t1: what a nerve fiber can follow of
    each channel is compared with a delayed copy of itself.  A delay is tried only if the stretch holds two
    of it.  Returns (pitch in Hz or 0, share of the sound that repeats, and for each channel how much of what
    the nerve can follow of it repeats at that pitch)."""
    n = t1 - t0
    lags = np.arange(int(FS / fmax), min(int(FS / fmin), n // 2) + 1)
    chans = np.nonzero(w > 0)[0]
    if len(lags) < 4 or len(chans) == 0:
        return 0.0, 0.0, None
    pad = min(t0, 240)
    raw = np.maximum(H.bands[:, chans, t0 - pad:t1], 0)
    fine = signal.sosfilt(M._FOLLOW, raw, axis=-1)[..., pad:]
    raw = raw[..., pad:]
    fine = (fine - fine.mean(-1, keepdims=True)) * g[chans][None]
    raw = (raw - raw.mean(-1, keepdims=True)) * g[chans][None]
    ac = np.fft.irfft(np.abs(np.fft.rfft(fine, 2 * n, axis=-1)) ** 2, 2 * n, axis=-1)[..., lags]
    ac = ac / ((raw ** 2).sum(-1)[..., None] + 1e-12) * (n / (n - lags))       # allow for the shorter overlap at long delays
    rows = np.zeros((N_CH, len(lags)))
    rows[chans] = ac.mean(0)
    kept = (fine ** 2).sum(-1) / ((raw ** 2).sum(-1) + 1e-12)                  # how much of each channel the nerve can follow at all
    own_rows = np.zeros((N_CH, len(lags)))                                      # the same comparison against that part alone
    own_rows[chans] = (ac / (kept[..., None] + 1e-12) * (kept[..., None] > 1e-3)).mean(0)
    total = (rows * w[:, None]).sum(0) / w.sum()
    low = np.nonzero(total < 0.3)[0]                   # skip the first slope down from "no delay at all"
    if len(low) == 0 or low[0] >= len(total) - 2:
        return 0.0, 0.0, None
    best = total[low[0]:].max()
    k = low[0] + int(np.argmax(total[low[0]:]))
    for j in range(low[0] + 1, len(total) - 1):        # the first clear peak, not a later multiple of it
        if total[j] >= 0.9 * best and total[j] >= total[j - 1] and total[j] >= total[j + 1]:
            k = j
            break
    a, b, c = total[k - 1], total[k], total[min(k + 1, len(total) - 1)]
    lag = lags[k] + (0.5 * (a - c) / (a - 2 * b + c) if abs(a - 2 * b + c) > 1e-12 else 0.0)
    return FS / lag, float(np.clip(total[k], 0.0, 1.0)), own_rows[:, k]


def band_sum(x):
    """Per-channel values added up into the 18 bands."""
    return np.stack([x[BAND_OF == b].sum(0) for b in range(N_BANDS)])


def measure(H, src, s0, s1, rise_unit=None, trail=False):
    """The values of one stretch of one source, measured over the stretch itself.  None if it holds nothing.
    With `trail` the slow rise and fall of loudness is read over the source's last half second, however short
    the stretch."""
    own, pw = src["own"], src["power"]
    if not own[:, s0:s1].any():
        return None
    ok = src["clean"][s0:s1]                           # steps in which no other sound lies over this one
    if ok.sum() < 4:
        ok = np.ones(s1 - s0, bool)
    own = own & np.pad(ok, (s0, own.shape[1] - s1))[None]
    new = pw[:, :, s0:s1][:, :, ok]
    w = new.mean(0).mean(1)                            # mean power in each channel
    if w.sum() <= 0:
        return None
    lf = np.log2(M.CF)
    center = (w * lf).sum() / w.sum()
    g0 = min(s0, max(src["start"], s1 - 10))           # Glide needs 50 ms; a shorter stretch borrows from what came just before
    track = pw.mean(0)[:, g0:s1] * src["clean"][g0:s1]
    cols = track.sum(0) > 0.05 * track.sum(0).max()
    glide = None                                       # sooner than 50 ms a broad sound's high channels simply answer first
    if cols.sum() >= 10:
        cen = (track[:, cols] * lf[:, None]).sum(0) / track[:, cols].sum(0)
        glide = float(np.polyfit(np.nonzero(cols)[0] * STEP, cen, 1)[0])
    g = gate(own, s0, s1)
    pitch, strength, at_pitch = repeats(H, w, s0 * SPS, s1 * SPS, g)
    td, agr, rows, shifts = place(H, pw * own[None], own, s0, s1)
    peak_hz, peak_db = M.peak_of(w)
    wb = band_sum(w)
    loud = wb > 10 ** ((M.FLOOR_DB - 93.0) / 10)
    ch = {"level": round(float(M.db(w.sum()) + 93.0), 1),
          "bands": [int(round(M.db(v) + 93.0)) if ok else None for v, ok in zip(wb, loud)],
          "center": round(float(2 ** center)), "spread": round(float(np.sqrt((w * (lf - center) ** 2).sum() / w.sum())), 2),
          "harmonicity": round(strength, 2)}
    if glide is not None:
        ch["glide"] = round(glide, 1) + 0.0            # no minus zero
    if peak_db >= 3.0:
        ch["peak"] = int(round(peak_hz / 5) * 5)
    if strength >= 0.5:
        ch["pitch"] = round(float(pitch), 1)
        fb = band_sum(at_pitch * w) / (wb + 1e-30)
        ch["follows"] = [round(float(np.clip(v, 0, 1)), 1) if ok else None for v, ok in zip(fb, loud)]
    if rise_unit is not None:                          # how fast it rose
        ch["rise_time"] = rise_steps(H, rise_unit) * M.STEP_MS
    if s1 - (src["start"] if trail else s0) >= 100:    # slow rise and fall of loudness, once there is half a second of it
        amp = np.sqrt(pw.mean(0)[:, s1 - 100:s1].sum(0))
        spec = np.abs(np.fft.rfft((amp - amp.mean()) * np.hanning(100), 800)) / (25 * amp.mean() + 1e-12)
        rates = np.fft.rfftfreq(800, STEP)
        k = int(np.argmax(spec * ((rates >= 1.5) & (rates <= 40))))
        if spec[k] >= 0.1:
            ch["flutter_rate"], ch["flutter_depth"] = round(float(rates[k]), 1), round(float(spec[k]), 2)
    by_band = []
    rb = band_sum(rows)
    for b in range(N_BANDS):
        by_band.append(int(round(M.direction_from(shifts[int(np.argmax(rb[b]))]))) if loud[b] and wb[b] > 0.01 * wb.max() else None)
    locus = {"direction": round(M.direction_from(td), 1), "time_difference": round(td / 5) * 5.0,
             "level_difference": round(float(M.db(new[1].sum()) - M.db(new[0].sum())), 1), "agreement": round(agr, 2),
             "direction_by_band": by_band}
    return {"locus": locus, "channels": ch, "cell_count": int(src["own"][:, s0:s1].sum())}


# ---------- events ----------
def band_change(src):
    """How much the pattern across the 18 bands moves at each step: the 20 ms after against the 20 ms before."""
    lev = np.maximum(M.db(band_sum(src["power"].mean(0))) + 93.0, M.FLOOR_DB)
    c = np.cumsum(np.pad(lev, ((0, 0), (1, 0))), axis=1)
    S = lev.shape[1]
    D = np.zeros(S)
    s = np.arange(MERGE, S - MERGE)
    before = (c[:, s] - c[:, s - MERGE]) / MERGE
    after = (c[:, s + MERGE] - c[:, s]) / MERGE
    cov = np.cumsum(np.pad(band_sum(src["covered"].astype(float)) > 0, ((0, 0), (1, 0))), axis=1)
    sounding = (np.maximum(before, after) > M.FLOOR_DB + 3) & (cov[:, s + MERGE] == cov[:, s - MERGE])
    D[s] = np.sqrt(((after - before) ** 2 * sounding).sum(0) / np.maximum(sounding.sum(0), 1))
    return D


def rise_steps(H, j):
    """How many 5 ms steps unit j took to come within 3 dB of the first peak of its rise."""
    u = H.units[j]
    rise = M.new_power(H.P.mean(0), u, u["mask"])[:, u["start"]:u["start"] + 20].sum(0)
    falls = np.nonzero(np.diff(rise) < 0)[0]
    top = rise[falls[0]] if len(falls) else rise.max()
    return int(np.argmax(rise >= top / 2)) + 1


def events(H, src, moves=True):
    """Where a source's stretches begin, as [step, kinds, unit that rose there or None], in one pass through time.
    start: a unit rises.  change: the band pattern moves, either quickly (the 20 ms after a moment against the
    20 ms before it) or by drifting away from what it was when the stretch began.  voicing: the sound turns
    repeating or noisy, or the share of it that repeats moves a long way.  pitch: the Pitch moves.  moved: the
    place between the microphones moves.
    Nothing new is marked within 20 ms of the last event: closer happenings are one event."""
    a, b = src["start"], src["stop"]
    rises = {H.units[j]["start"]: j for j in src["units"] if a < H.units[j]["start"] < b}
    lev = np.maximum(M.db(band_sum(src["power"].mean(0))) + 93.0, M.FLOOR_DB)
    cov = band_sum(src["covered"].astype(float)) > 0
    D = band_change(src)
    Pm, own, clean = src["power"].mean(0), src["own"], src["clean"]
    out = [[a, {"start"}, src["units"][0]]]
    st = {"last": a, "pat": None, "f0": None, "h": None, "drift": 0, "pp": [], "ph": [], "risen": a + rise_steps(H, src["units"][0])}
    voiced, pv, td_ref, pm = None, [], None, []

    def mark(s, kind, j=None):
        if s - st["last"] < MERGE:                     # one event with the last
            out[-1][1].add(kind)
            out[-1][2] = j if out[-1][2] is None else out[-1][2]
        else:
            out.append([s, {kind}, j])
            st.update(last=s, pat=None, f0=None, h=None, drift=0, pp=[], ph=[],     # the new pattern is read once the rise or change is over
                      risen=s + (rise_steps(H, j) if j is not None else 2))

    for s in range(a + 1, b - MERGE):
        if s in rises:
            mark(s, "start", rises[s])
            continue
        if s - st["risen"] >= MERGE and s - st["last"] >= MERGE:
            if st["pat"] is None:                      # the pattern the stretch began with: 20 ms of it, once any rise is over
                st["pat"] = (lev[:, st["risen"]:st["risen"] + MERGE].mean(1), cov[:, st["risen"]:st["risen"] + MERGE].any(1))
            need, past = CHANGE_DB, D[max(a + MERGE, s - 200):s - MERGE]
            if len(past) >= 20:                        # a noisy sound's pattern never holds still: ask for more than its quiet movement
                need = max(need, CHANGE_K * np.percentile(past, 25))
            if D[s] >= need and D[s] >= D[s - 2:s + 3].max():
                mark(s, "change")
                continue
            cur = lev[:, s:s + MERGE].mean(1)
            on = (np.maximum(st["pat"][0], cur) > M.FLOOR_DB + 3) & ~st["pat"][1] & ~cov[:, s:s + MERGE].any(1)
            far = on.any() and np.sqrt(np.mean((cur - st["pat"][0])[on] ** 2)) >= need
            st["drift"] = st["drift"] + 1 if far else 0
            if st["drift"] == 3:                       # away from where the stretch began, and still away 10 ms later
                mark(s - 2, "change")
                continue
        if (s - a) % 2 == 0 and s - 4 >= a and clean[s - 4:s + 4].all():      # 40 ms around this moment, every 10 ms
            w = Pm[:, s - 4:s + 4].mean(1)
            if w.sum() > 0:
                f0, h, _ = repeats(H, w, (s - 4) * SPS, (s + 4) * SPS, gate(own, s - 4, s + 4), fmin=70.0)
                voiced = h >= 0.5 if voiced is None else voiced
                now = h >= (0.4 if voiced else 0.6)        # it must cross 0.5 by a clear margin to switch
                pv = pv + [s] if now != voiced else []
                settled = s - 4 >= st["risen"]         # the stretch's own values are read once any rise is over
                st["h"] = h if st["h"] is None and settled else st["h"]
                st["ph"] = st["ph"] + [s] if st["h"] is not None and abs(h - st["h"]) >= HARM_STEP else []
                if len(pv) == 2:                       # stayed across for 10 ms more
                    voiced, at, pv = now, pv[0], []
                    mark(at, "voicing")
                elif len(st["ph"]) == 3:               # or moved a long way without crossing, and stayed there for 20 ms more
                    mark(st["ph"][0], "voicing")
                elif now and voiced and settled:
                    st["f0"] = f0 if st["f0"] is None else st["f0"]
                    st["pp"] = st["pp"] + [s] if abs(np.log2(f0 / st["f0"])) >= np.log2(1 + PITCH_STEP) else []
                    if len(st["pp"]) == 2:
                        mark(st["pp"][0], "pitch")
        if moves and (s - a) % 4 == 0 and s - 4 >= a and clean[s - 4:s + 4].all():   # 40 ms around this moment, every 20 ms
            p = place(H, src["power"], own, s - 4, s + 4, step_us=10.0)
            if p is not None and p[1] >= 0.5:
                td_ref = p[0] if td_ref is None else td_ref
                pm = pm + [s] if abs(p[0] - td_ref) >= MOVE_US else []
                if len(pm) == 2:
                    td_ref, at, pm = p[0], pm[0], []
                    mark(at, "moved")
    return sorted(out, key=lambda e: e[0])


def extract(H, moves=True, every=None):
    """Everything the extractors emit: for each source its stretches in time order and the time it stopped.
    A stretch is one candidate.  It is stamped with the time and the event that began it.
    With `every` the sources are cut into equal slices of that many 5 ms steps instead, for comparison."""
    out = []
    for k, src in enumerate(H.sources):
        if every:
            ev = [[s, {"slice"}, None] for s in range(src["start"], src["stop"], every)]
            ev[0] = [src["start"], {"start"}, src["units"][0]]
        else:
            ev = events(H, src, moves)
        recs = []
        for (s0, kinds, j), nxt in zip(ev, ev[1:] + [[src["stop"]]]):
            m = measure(H, src, s0, nxt[0], j)
            if m:
                recs.append({"time": round(s0 * STEP, 3), "event": "+".join(sorted(kinds)), "lane": "hearing", "feature_kind": "sound",
                             **m, "salience": 0.0, "_len": round((nxt[0] - s0) * STEP, 3), "_source": k})
        if recs:
            out.append({"stretches": recs, "stop": round(src["stop"] * STEP, 3), "_source": k})
    return out


def flat(rec, bands=True):
    """One stretch's values by name, the way Deltas compare them."""
    ch, lo = rec["channels"], rec["locus"]
    v = {k: ch[k] for k in SCALARS if k in ch}
    v.update({k: lo[k] for k in PLACE})
    if bands:
        v.update({f"band_{b + 1}": x for b, x in enumerate(ch["bands"]) if x is not None})
        v.update({f"follows_{b + 1}": x for b, x in enumerate(ch.get("follows", [])) if x is not None})
    return v


def moved(key, old, new):
    base = key.split("_")[0] if key.startswith(("band_", "follows_")) else key
    if base in PERCENT:
        return abs(np.log2(new / old)) >= np.log2(1 + TOL[base])
    return abs(new - old) >= TOL[base]


def transforms(stretches, bands=True):
    """For each stretch after the first, its Deltas against the stretch before: the type of value, its change,
    and how long the old value had held.  A value that stays within its tolerance has no Delta and goes on
    holding; a list with nothing in it is the empty Transform."""
    held, since, out = {}, {}, []
    for i, rec in enumerate(stretches):
        vals, t, ds = flat(rec, bands), rec["time"], []
        for k, v in vals.items():
            if k in held and moved(k, held[k], v):
                ds.append({"type": k.upper(), "value": round(v - held[k], 2), "duration": round(t - since[k], 3)})
            if k not in held or moved(k, held[k], v):
                held[k], since[k] = v, t
        for k in [k for k in held if k not in vals]:   # a value that is gone is not compared
            del held[k], since[k]
        if i:
            out.append(ds)
    return out


# ---------- each Feature with its own events ----------
GRID = 4                  # a Feature is followed in readings of this many 5 ms steps: 20 ms
FIT = 0.45                # a straight move must pass this close to every reading, as a share of the tolerance:
#                           under half, so that a jump of one tolerance can never be drawn as one long slow move


def follow(H, grid=GRID):
    """Every source read `grid` steps at a time.  A reading taken while a later sound lies over the source is
    marked not clean: the source is not judged there."""
    out = []
    for k, src in enumerate(H.sources):
        recs = []
        for s0 in range(src["start"], src["stop"], grid):
            s1 = min(s0 + grid, src["stop"])
            m = measure(H, src, s0, s1, src["units"][0] if s0 == src["start"] else None, trail=True)
            if m:
                recs.append({"time": round(s0 * STEP, 3), "lane": "hearing", "feature_kind": "sound", **m,
                             "_clean": bool(src["clean"][s0:s1].all()), "_len": round((s1 - s0) * STEP, 3), "_source": k})
        if recs:
            out.append({"stretches": recs, "start": round(src["start"] * STEP, 3), "stop": round(src["stop"] * STEP, 3), "_source": k})
    return out


def values(rec):
    """One reading's values by Feature name: every scalar, every band, and the direction of every band."""
    v = flat(rec)
    v.update({f"direction_band_{b + 1}": x for b, x in enumerate(rec["locus"]["direction_by_band"]) if x is not None})
    return v


def kind_of(name):
    """The kind of Feature a name belongs to: band_7 is a band, direction_band_7 a direction."""
    return "direction" if name.startswith("direction_band_") else name.split("_")[0] if name.startswith(("band_", "follows_")) else name


def steps(v, tol):
    """Held values: the places where the track has moved `tol` away from the value last emitted."""
    out = [0]
    for i in range(1, len(v)):
        if abs(v[i] - v[out[-1]]) >= tol:
            out.append(i)
    return out


def ramps(v, tol):
    """Movements: the places where one straight move ends and the next begins.  A move is ended at the last
    reading at which a straight line from its start still passed within `tol` of every reading on the way."""
    out, a = [0], 0
    for i in range(2, len(v)):
        k = np.arange(a + 1, i)
        if np.abs(v[k] - (v[a] + (v[i] - v[a]) * (k - a) / (i - a))).max() > tol:
            a = i - 1
            out.append(a)
    if len(v) > 1:
        out.append(len(v) - 1)
    return out


def feature_events(sound, how=ramps, scale=1.0):
    """One followed source with each Feature as its own items, in time order.  An item is a Feature holding a
    value, or moving in a straight line from one value to another: {"time", "duration", "from", "to"}, with
    from equal to to when it held.  A Feature that goes away (a band falling silent, the Pitch ending) stops,
    and starts again with a new item if it comes back.  `how`: ramps for moves and holds, steps for holds
    only, None for every reading as it is.  Frequencies are followed by ratio."""
    recs = [r for r in sound["stretches"] if r["_clean"]] or sound["stretches"]
    read = [(r["time"], values(r)) for r in recs]
    feats = {}
    for name in dict.fromkeys(k for _, v in read for k in v):
        base = kind_of(name)
        log = base in PERCENT
        tol = (np.log2(1 + TOL[base]) if log else TOL[base]) * scale
        runs, run = [], []
        for i, (t, v) in enumerate(read):              # a run: the Feature present in one reading after another
            if name in v:
                run.append((t, np.log2(v[name]) if log else float(v[name])))
            if run and (name not in v or i == len(read) - 1):
                runs.append((run, t if name not in v else sound["stop"]))
                run = []
        items = []
        for run, end in runs:
            t, x = np.array([p[0] for p in run]), np.array([p[1] for p in run])
            idx = list(range(len(x))) if how is None else how(x, tol * FIT if how is ramps else tol)
            mine = []                                  # [from time, to time, from value, to value]
            for i, j in zip(idx, idx[1:]):
                holding = bool(mine) and mine[-1][2] == mine[-1][3] and mine[-1][1] == t[i]
                ref = mine[-1][2] if holding else x[i]
                if how is ramps and (abs(x[j] - x[i]) >= tol or abs(x[j] - ref) >= tol):
                    mine.append([t[i], t[j], x[i], x[j]])          # it moved
                elif how is ramps and holding:
                    mine[-1][1] = t[j]                             # it is still within its tolerance of the value it holds
                else:
                    mine.append([t[i], t[j], x[i], x[i]])
            if how is ramps and mine and mine[-1][2] == mine[-1][3]:
                mine[-1][1] = end                      # it was holding: it goes on holding until the Feature stops
            else:
                mine.append([t[idx[-1]], end, x[idx[-1]], x[idx[-1]]])
            back = (lambda a: round(float(2 ** a), 1)) if log else (lambda a: round(float(a), 2))
            items += [{"time": round(float(a), 3), "duration": round(float(b - a), 3), "from": back(u), "to": back(v)} for a, b, u, v in mine]
        feats[name] = items
    first = sound["stretches"][0]["channels"]
    return {"start": sound["start"], "stop": sound["stop"], "features": feats, "rise_time": first.get("rise_time"), "_source": sound.get("_source")}


def value_at(items, t, log=False):
    """A Feature's value at time t from its items, or None where it is absent."""
    for it in items:
        if it["time"] - 1e-9 <= t < it["time"] + it["duration"] - 1e-9:
            f = (t - it["time"]) / it["duration"] if it["duration"] else 0.0
            if log:
                return float(it["from"] * (it["to"] / it["from"]) ** f)
            return it["from"] + (it["to"] - it["from"]) * f
    return None


def count_events(fe):
    """How many events one source's Features emit, by kind of Feature: one for each item, and a stop each time
    a Feature goes away."""
    out = {}
    for name, items in fe["features"].items():
        stops = sum(1 for a, b in zip(items, items[1:] + [None]) if b is None or round(a["time"] + a["duration"], 3) != b["time"])
        out[kind_of(name)] = out.get(kind_of(name), 0) + len(items) + stops
    return out


def moves_of(fe):
    """Every move of one source's Features as a Delta: the type of Feature, the change in its value, and how
    long the change took.  A Feature that held has no Delta."""
    return [{"type": name.upper(), "value": round(it["to"] - it["from"], 2), "duration": it["duration"], "time": it["time"]}
            for name, items in fe["features"].items() for it in items if it["to"] != it["from"]]


def rebuilt(fe, grid=GRID):
    """Readings every `grid` steps made from one source's items alone, in the shape generate() takes."""
    recs, t, f = [], fe["start"], fe["features"]
    while t < fe["stop"] - 1e-9:
        v = {k: value_at(items, t, kind_of(k) in PERCENT) for k, items in f.items()}
        v = {k: x for k, x in v.items() if x is not None}
        ch = {k: v[k] for k in SCALARS if k in v}
        ch.setdefault("harmonicity", 0.0)
        ch["bands"] = [v.get(f"band_{b + 1}") for b in range(N_BANDS)]
        if "pitch" in ch:
            ch["follows"] = [v.get(f"follows_{b + 1}") for b in range(N_BANDS)]
        if not recs and fe["rise_time"] is not None:
            ch["rise_time"] = fe["rise_time"]
        lo = {k: v.get(k, 0.0) for k in PLACE}
        lo["direction_by_band"] = [v.get(f"direction_band_{b + 1}") for b in range(N_BANDS)]
        recs.append({"time": round(t, 3), "channels": ch, "locus": lo})
        t += grid * STEP
    return {"stretches": recs, "stop": fe["stop"]}


OWN_MOVES = tuple(k for k in ("bands", "level", "center", "spread", "peak", "harmonicity", "pitch", "follows", "rise_time",
                              "direction", "direction_by_band", "level_difference"))      # what generate() uses with per-Feature events:
# Glide and Flutter are left out, because each Feature's own moves already carry the sliding and the swelling


# ---------- generators: from the candidates back to sound ----------
ALL = ("bands", "level", "center", "spread", "peak", "harmonicity", "pitch", "follows", "glide", "flutter",
       "rise_time", "direction", "direction_by_band", "level_difference")


def channel_levels(ch, use):
    """The level each ear channel should get from one stretch's values, in dB, or -inf where it is silent."""
    lf = np.log2(M.CF)
    if "bands" in use:
        out = np.full(N_CH, -np.inf)
        for b, lev in enumerate(ch["bands"]):
            if lev is not None:
                out[BAND_OF == b] = lev - M.db((BAND_OF == b).sum())
        return out
    cen = np.log2(ch["center"]) if "center" in use else np.log2(1000.0)      # without the bands: a hump at Center, Spread wide
    env = np.exp(-0.5 * ((lf - cen) / max(ch["spread"] if "spread" in use else 0.4, 0.05)) ** 2)
    if "peak" in use and "peak" in ch:
        env = env + np.exp(-0.5 * ((lf - np.log2(ch["peak"])) / 0.06) ** 2)
    return (ch["level"] if "level" in use else 62.0) + M.db(env / env.sum())


def generate(found, dur, use=ALL, seed=0, passes=2, spread=0.0):
    """Sound made from nothing but candidates.  For every source a noise and a stack of overtones at the Pitch
    are passed through the ear's own filters; in each stretch every channel is turned up or down until it has
    the level the stretch's values call for (the bands, or Center, Spread and Peak), the overtones are given
    the share of each band that follows the Pitch, and the result is placed between the two channels by the
    stretch's place.  A value not named in `use` is left out: no Pitch gives noise only, no place puts it in
    the middle.  `spread`: 0 starts every overtone at the same instant of each period, so the voice is a row of
    sharp clicks; 1 spreads the overtones over the period.  No Feature says which, so it is the generator's choice."""
    n = int(round(dur * FS))
    S = n // SPS
    rng = np.random.default_rng(seed)
    lf = np.log2(M.CF)
    t_step = (np.arange(S) + 0.5) * STEP
    out = np.zeros((2, n))
    for srcrec in found:
        recs = srcrec["stretches"]
        want = np.full((N_CH, S), -np.inf)             # level called for in each channel at each step
        voiced = np.zeros((N_CH, S))                   # share of it that repeats at the Pitch
        f0 = np.zeros(S)
        td, ld = np.zeros((N_CH, S)), np.zeros(S)
        spans = []
        for i, r in enumerate(recs):
            s0 = int(round(r["time"] / STEP))
            s1 = min(int(round((recs[i + 1]["time"] if i + 1 < len(recs) else srcrec["stop"]) / STEP)), S)
            if s1 <= s0:
                continue
            ch, lo = r["channels"], r["locus"]
            spans.append((s0, s1))
            base = channel_levels(ch, use)
            want[:, s0:s1] = base[:, None]
            if "glide" in use and abs(ch.get("glide", 0.0)) >= 1.0:          # the whole pattern slides along the frequency axis
                ok = np.isfinite(base)
                for s in range(s0, s1):
                    at = lf - ch["glide"] * (t_step[s] - (s0 + s1) / 2 * STEP)
                    want[:, s] = np.where((at >= lf[ok].min() - 0.2) & (at <= lf[ok].max() + 0.2), np.interp(at, lf[ok], base[ok]), -np.inf)
            if "flutter" in use and "flutter_rate" in ch:
                want[:, s0:s1] += 20 * np.log10(1 + ch["flutter_depth"] * np.cos(2 * np.pi * ch["flutter_rate"] * t_step[s0:s1]))
            if "pitch" in use and "pitch" in ch:
                f0[s0:s1] = ch["pitch"]
                share = ch["harmonicity"] if "harmonicity" in use else 1.0
                voiced[:, s0:s1] = share
                if "follows" in use and "follows" in ch:
                    for b, v in enumerate(ch["follows"]):
                        if v is not None:
                            voiced[BAND_OF == b, s0:s1] = v
            if "direction_by_band" in use:
                unit_td = np.sin(np.deg2rad(lo["direction"])) * M.MIC_GAP / M.SOUND_SPEED * 1e6
                for b, deg in enumerate(lo["direction_by_band"]):
                    td[BAND_OF == b, s0:s1] = unit_td if deg is None else np.sin(np.deg2rad(deg)) * M.MIC_GAP / M.SOUND_SPEED * 1e6
            elif "direction" in use:
                td[:, s0:s1] = np.sin(np.deg2rad(lo["direction"])) * M.MIC_GAP / M.SOUND_SPEED * 1e6
            if "level_difference" in use:
                ld[s0:s1] = lo["level_difference"]
        if not spans:
            continue
        a, b = spans[0][0], spans[-1][1]
        phase = 2 * np.pi * np.cumsum(np.repeat(f0, SPS)) / FS
        f_s = np.repeat(f0, SPS)
        tone = np.zeros(S * SPS)
        top = int(7000 / max(f0[f0 > 0].min(), 60.0)) if (f0 > 0).any() else 0
        for k in range(1, top + 1):
            tone += np.cos(k * phase + spread * np.pi * k * k / top) * ((f_s > 0) & (k * f_s < 7000))
        carriers = [M.ear(tone), M.ear(rng.standard_normal(S * SPS))]         # each (channels, samples)
        cpow = [M.frames(c ** 2, M.STEP_MS) for c in carriers]
        fix = np.zeros((N_CH, S))                      # correction found by listening to the result with the same ear
        for _ in range(passes):
            gains = [np.zeros((N_CH, S)), np.zeros((N_CH, S))]
            for s0, s1 in spans:
                p = 10 ** ((want[:, s0:s1] + fix[:, s0:s1] - 93.0) / 10)      # -inf gives 0
                have = [c[:, s0:s1].mean(1, keepdims=True) for c in cpow]
                v = np.clip(np.where(have[0] > 1e-4 * have[0].max(), voiced[:, s0:s1], 0.0), 0.0, 1.0)   # a channel the overtones do not reach gets noise
                gains[0][:, s0:s1] = np.sqrt(v * p / (have[0] + 1e-30))
                gains[1][:, s0:s1] = np.sqrt((1 - v) * p / (have[1] + 1e-30))
            if "rise_time" in use and "rise_time" in recs[0]["channels"]:
                k = max(int(recs[0]["channels"]["rise_time"] / M.STEP_MS), 1)
                ramp = np.clip((np.arange(S) - a + 1) / k, 0, 1)
                gains = [g * ramp for g in gains]
            y = sum(c[:, :S * SPS] * ndi.uniform_filter1d(np.repeat(g, SPS, axis=1), 2 * SPS, axis=1, mode="constant")
                    for c, g in zip(carriers, gains))
            y = np.stack([signal.lfilter(bb, aa, y[c][::-1])[::-1] for c, (bb, aa) in enumerate(M._BANK)]) / M.BANK_GAIN
            got = M.frames(M.ear(y.sum(0)) ** 2, M.STEP_MS)
            for s0, s1 in spans:                       # per band: called for against what came out
                gb = band_sum(got[:, s0:s1].mean(1))
                wb = band_sum(10 ** ((want[:, s0:s1].mean(1) - 93.0) / 10))
                err = np.where((wb > 0) & (gb > 0), M.db(wb) - M.db(gb), 0.0)
                fix[:, s0:s1] += np.clip(err, -12, 12)[BAND_OF][:, None]
        for c in range(N_CH):                          # place each channel between the two microphones
            if not np.any(y[c]):
                continue
            for d in np.unique(np.round(td[c, a:b] / 10) * 10):
                on = np.repeat((np.round(td[c] / 10) * 10 == d) & (np.arange(S) >= a) & (np.arange(S) < b), SPS).astype(float)
                on = ndi.uniform_filter1d(on, SPS, mode="constant")
                piece = y[c] * on
                side = 10 ** (np.repeat(ld, SPS) / 40)
                piece = piece * np.sqrt(2 / (side ** 2 + side ** -2))         # the two microphones together keep the level called for
                out[0, :S * SPS] += M.shift_samples(piece / side, 0.001 + d * 1e-6 / 2)
                out[1, :S * SPS] += M.shift_samples(piece * side, 0.001 - d * 1e-6 / 2)
    return out


def cut_out(H, src):
    """The part of the recording the extractor counts as one source's own, as a left-right pair."""
    return M.cut_out(H, np.clip(src["power"].mean(0) / (H.P.mean(0) + 1e-12), 0, 1))


if __name__ == "__main__":
    assert all((BAND_OF == b).any() for b in range(N_BANDS)), "a band has no ear channel"
    H = hear(M.scene())
    X = extract(H)
    hum = X[0]["stretches"]
    print("sources", len(X), [(x["stretches"][0]["time"], len(x["stretches"]), x["stop"]) for x in X])
    print("hum", hum[0]["channels"], hum[0]["locus"])
    assert abs(hum[0]["channels"]["pitch"] - 200) <= 2 and abs(hum[0]["locus"]["time_difference"] + 225) <= 15, "the hum is off"
    # a hum that rises from 200 to 225 Hz at 1.0 s: one event there, and a Pitch Delta that says how long 200 had held
    a, b = M.harmonic(200.0, 1.9), M.harmonic(225.0, 1.9)
    k = int(0.9 * FS)
    fade = np.clip((np.arange(len(a)) - k) / (0.01 * FS), 0, 1)
    lr = M.scene(only=[]) + M.hear(M.mix(M.DUR, (0.1, 0.3 * M.ramp(a * (1 - fade) + b * fade, 20))), -40.0, 2.0)
    Y = extract(hear(lr))
    st = Y[0]["stretches"]
    ds = transforms(st, bands=False)
    print("stepped hum", [(s["time"], s["event"], s["channels"].get("pitch")) for s in st], ds)
    assert len(st) == 2 and abs(st[1]["time"] - 1.0) <= 0.03, "the step in pitch was not found once"
    d = [x for x in ds[0] if x["type"] == "PITCH"][0]
    assert abs(d["value"] - 25) <= 2 and abs(d["duration"] - 0.89) <= 0.04, d
    # generated from the candidates alone and heard again: the same Pitch, Level and place
    Z = extract(hear(generate(Y, M.DUR)))
    back = Z[0]["stretches"]
    print("heard again", [(s["time"], s["channels"]["level"], s["channels"].get("pitch"), s["locus"]["time_difference"]) for s in back])
    assert abs(back[0]["channels"]["pitch"] - 200) <= 2 and abs(back[0]["channels"]["level"] - st[0]["channels"]["level"]) <= 3
    # each Feature with its own events: the steady hum holds, and the hum that steps in pitch has one Pitch move
    assert ramps(np.array([0, 2, 4, 6, 8, 10.]), 1) == [0, 5] and ramps(np.array([0, 0, 0, 10, 10, 10.]), 1) == [0, 2, 3, 5]
    assert steps(np.array([0, 1, 2, 3, 4, 5.]), 3) == [0, 3]
    F = [feature_events(x) for x in follow(H)]
    print("hum, its own events:", {k: len(v) for k, v in F[0]["features"].items() if len(v) > 1}, count_events(F[0]))
    assert len(F[0]["features"]["pitch"]) == 1 and F[0]["features"]["pitch"][0]["from"] == F[0]["features"]["pitch"][0]["to"], F[0]["features"]["pitch"]
    G = [feature_events(x) for x in follow(hear(lr))]
    pm = [d for d in moves_of(G[0]) if d["type"] == "PITCH"]
    print("stepped hum, Pitch moves:", pm)
    assert len(pm) == 1 and abs(pm[0]["value"] - 25) <= 2 and pm[0]["duration"] <= 0.06 and abs(pm[0]["time"] - 1.0) <= 0.04, pm
    made = generate([rebuilt(g) for g in G], M.DUR, OWN_MOVES)
    assert np.isfinite(made).all(), "the generated sound holds samples that are not numbers"
    Z = follow(hear(made))
    assert abs(Z[0]["stretches"][5]["channels"]["pitch"] - 200) <= 2 and abs(Z[0]["stretches"][-5]["channels"]["pitch"] - 225) <= 3, "generated from the events, the step is lost"
    # a source well to one side (the hiss, 11 dB louder in one microphone) is generated at the Level it emitted
    hiss = F[5]
    ts = np.arange(hiss["start"] + 0.1, hiss["start"] + 0.25, 0.02)
    want = M.db(np.mean([10 ** (value_at(hiss["features"]["level"], t) / 10) for t in ts]))
    back = hear(generate([rebuilt(hiss)], M.DUR, OWN_MOVES)).P.mean(0)[:, int(ts[0] / STEP):int((ts[-1] + 0.02) / STEP)]
    got = M.db(back.mean(1).sum()) + 93.0
    print("hiss alone: Level emitted %.1f, generated %.1f" % (want, got))
    assert abs(got - want) <= 1.0, "a source to one side is generated at the wrong Level"
    print("ok")
