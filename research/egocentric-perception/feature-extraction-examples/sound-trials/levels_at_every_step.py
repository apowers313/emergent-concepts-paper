"""A trial, not part of the page: three changes for sounds that clip 10 blurs or drops.

1. The level of each band at every 5 ms step, read over a stretch that fits the band, where a source has no Pitch.  In clips 4 to 10 the level of a band is
   read once every 20 ms and generated flat for those 20 ms.  Anything faster is lost: the pulses of a creaky voice
   7 to 16 ms apart come out as steady noise, the start of a vowel is spread over the 20 ms it falls in and so
   begins early, and a siren that swings between two bands every 30 ms has one reading for each swing.  The
   simulated ear already gives the power of every channel every 5 ms.  Where a source has a Pitch its levels
   stay as they were, read over 20 ms: a level read faster than the voice's own period follows the pulses of the
   voice and not the voice (tried: it made the man's voice worse).
2. The tone kept running.  generate() starts a source's tone at the first reading with a Pitch, and the ear's low
   channels take 10 to 15 ms to ring up, so the sound dips where the tone takes over from noise.  Here a reading
   without a Pitch within 30 ms of one with a Pitch is given that Pitch with no band following it: the tone is
   running and is not heard.
3. A source goes on for as long as audible sound continues at its place.  On the page, sound that no start
   claimed is given to a source only inside the span of that source's own starts, so a soft sound that trails a
   loud one (the "th" after a vowel) is held by no source and is silent in every generated clip.  A source that
   only goes on gives way to one at the same place that is still inside its own starts.

Every other Feature is as in clip 10 (sound-trials/what_makes_the_voices_raspy.py).

Tried and left out: generate() smooths every change of level over 10 ms; over 5 or 2.5 ms the man's creaky first
word followed the recording's ups and downs a little better (0.26 to 0.46) and nothing else moved.  Not fixed by
any of this: that word is six irregular voice pulses 7 to 16 ms apart, it has no Pitch, and it is still made from
noise; and the siren is still made from noise in its two bands and not from a tone.

Run from the page folder:
  python3 sound-trials/levels_at_every_step.py measure [sound ...]     each change added in turn: how far the clip is from the
                                                                       recording at 5 ms and at 20 ms, and events a second
  python3 sound-trials/levels_at_every_step.py look <sound> <t0> <t1> [band ...]   one stretch step by step, before and after
  python3 sound-trials/levels_at_every_step.py make [sound ...]        clip 11 of the comparison page, for every sound if none is named
  python3 sound-trials/levels_at_every_step.py make-12 [sound ...]     clip 12: clip 11 with the noise the generator makes for each band
                                                                       kept out of the other bands (noise_out_of_other_bands below)
  python3 sound-trials/levels_at_every_step.py check-noise-inside      the one check of that change, on a made-up source
"""
import copy
import os
import sys
from multiprocessing import Pool

import numpy as np
from scipy import ndimage as ndi

sys.path.insert(0, ".")
sys.path.insert(0, "sound-trials")
import what_makes_the_voices_raspy as R
from heard_from_switch_on import heard
from quality_steps import distance

A, M, T, Z, N, FS, SPS, NB = R.A, R.M, R.T, R.Z, R.N, R.FS, R.SPS, R.NB


def clip_11_with_other_noise():
    """Clip 11 again with the generator's noise drawn anew: shows how far a score moves when nothing that a
    listener could tell apart has changed."""
    global LABEL
    from functools import partial
    A.generate, LABEL = partial(A.generate, seed=1), "11n-as-11-with-other-noise-in-the-generator"


def noise_out_of_other_bands(y):
    """Each channel's sound (channels x samples) with everything that lies in another band removed.  Below the
    lowest band and above the highest there is no other band, so the two outermost bands keep their outer side.
    (Tried first with every band cut at both of its own edges: the lowest band reads rumble from under the ear's
    range, and all of it was then made inside that band, 2 dB louder than before in the real places.)"""
    f = np.fft.rfftfreq(y.shape[1], 1 / FS)
    lo = np.where(A.BAND_OF == 0, 0.0, A.BAND_EDGES[A.BAND_OF])[:, None]
    hi = np.where(A.BAND_OF == NB - 1, np.inf, A.BAND_EDGES[A.BAND_OF + 1])[:, None]
    return np.fft.irfft(np.fft.rfft(y, axis=1) * ((f[None] >= lo) & (f[None] < hi)), y.shape[1], axis=1)


def generator_with_noise_out_of_other_bands():
    """A.generate with one change.  It makes every band's noise through the ear's own channels, which are wider
    than a band, so a loud band puts noise into the bands beside it that no Feature asked for (measured:
    sound_a_loud_band_puts_into_the_band_above.py,a one-off check, not kept in the repository).  Here the noise made for a band is kept out of every other
    band before the generator listens to its result.  The overtones of the Pitch and the Tones are lines already and are
    left as they are.  The change is made in the generator's own text, so that nothing else can differ."""
    import inspect
    text = inspect.getsource(_generate)
    old = ("""            y = sum(c[:, :S * SPS] * ndi.uniform_filter1d(np.repeat(g, SPS, axis=1), 2 * SPS, axis=1, mode="constant")
                    for c, g in zip(carriers, gains))
            y = np.stack([signal.lfilter(bb, aa, y[c][::-1])[::-1] for c, (bb, aa) in enumerate(M._BANK)]) / M.BANK_GAIN
""")
    new = ("""            y = [c[:, :S * SPS] * ndi.uniform_filter1d(np.repeat(g, SPS, axis=1), 2 * SPS, axis=1, mode="constant")
                 for c, g in zip(carriers, gains)]
            y = [np.stack([signal.lfilter(bb, aa, part[c][::-1])[::-1] for c, (bb, aa) in enumerate(M._BANK)]) / M.BANK_GAIN for part in y]
            y = y[0] + NOISE_INSIDE_ITS_BAND(y[1])
""")
    assert text.count(old) == 1, "the page's generator has changed: look at A.generate again"
    space = dict(vars(A), NOISE_INSIDE_ITS_BAND=noise_out_of_other_bands)
    exec(text.replace(old, new), space)
    return space["generate"]


_generate = A.generate


def clip_12():
    global LABEL
    A.generate, LABEL = generator_with_noise_out_of_other_bands(), "12-as-11-with-the-noise-of-each-band-kept-out-of-the-other-bands"


LABEL = "11-as-10-with-levels-at-every-step-where-there-is-no-pitch"
_sources = A.sources


# ---------- 3: a source goes on while sound continues at its place ----------
def sources_going_on(H):
    """A.sources with one change, marked below."""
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
        src["starts_end"] = src["span"][1]             # added: where the span of its own starts ends
    for s0 in range(0, S - 7, 8):
        chans = np.nonzero(free[:, s0:s0 + 8].any(1))[0]
        act = [src for src in out if src["td"] is not None and src["span"][0] < s0 + 8 and src["span"][1] >= s0]      # changed: > s0
        if len(chans) == 0 or not act:
            continue
        w = np.zeros(C)
        w[chans] = Pm[chans, s0:s0 + 8].mean(1)
        _, _, rows, shifts, _ = M.between_ears(H.bands, w, s0 * SPS, (s0 + 8) * SPS, None, step_us=10.0)
        for c in chans:
            td = shifts[int(np.argmax(rows[c]))]
            here = [src for src in act if abs(td - src["td"]) <= A.SAME_PLACE_US]
            if here:                                   # changed: a source still inside its own starts comes before one that only goes on
                home = min(here, key=lambda src: (src["starts_end"] <= s0, abs(td - src["td"])))
                lo = max(s0, home["span"][0])
                home["extra"][c, lo:s0 + 8] |= free[c, lo:s0 + 8]                      # changed: only up to the end of its span
                home["span"] = (home["span"][0], max(home["span"][1], s0 + 8))         # changed: it goes on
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


def load(name, going_on):
    """(recording, what the ear heard, 20 ms readings with the new Pitch and the Tones, samples of silence in front,
    what generate() uses, whether each band is judged on its own)."""
    A.sources = sources_going_on if going_on else _sources
    try:
        kind, key = Z.SOUNDS[name]
        if kind == "real-on":
            lr, H, _ = heard(key)
            H.sources = A.sources(H)
            S, lead, use = A.follow(H), int(Z.LEAD * FS), tuple(k for k in A.OWN_MOVES if k not in ("direction", "direction_by_band"))
        else:
            lr, H, S, lead, use = Z.sound(name)
    finally:
        A.sources = _sources
    return lr, H, N.with_new_pitch(H, Z.with_tones(H, S), lone=True), lead, use, kind == "real-on"


# ---------- 1: levels at every step where there is no Pitch ----------
# How many 5 ms steps each band's level is read over.  A band W Hz wide cannot change faster than in about 1 / W
# seconds, and a noise that fills it wanders by itself the more, the shorter the time it is read over, so a
# narrow band read fast emits events for nothing.  Each band is read over 1 / (its width in Hz) seconds, never
# under one step and never over the 20 ms of the readings so far: 20 ms up to 250 Hz, 15 ms up to 400 Hz, 10 ms
# up to 800 Hz, 5 ms above.  Tried with 2 / width (10 ms up to 2,000 Hz): a fifth fewer events, but the siren's
# swing between its two bands then followed the recording's at 0.55 and not 0.67.
STRETCH = np.clip(np.ceil(1.0 / np.diff(A.BAND_EDGES) / A.STEP - 1e-9), 1, A.GRID).astype(int)
FITTED = True


def step_bands(src):
    """The level of each band at every 5 ms step of a source, read over the band's own stretch around the step,
    in dB as a 20 ms reading gives it; nan where silent."""
    wb = A.band_sum(src["power"].mean(0)[:, src["start"]:src["stop"]])
    if FITTED:
        wb = np.stack([ndi.uniform_filter1d(wb[b], int(n), mode="nearest") for b, n in enumerate(STRETCH)])
    lev = np.round(M.db(wb) + 93.0)
    lev[wb <= 10 ** ((M.FLOOR_DB - 93.0) / 10)] = np.nan
    return lev


def events(s, src, by_band):
    """Each Feature's events for one source as in clip 10, with every band's events made from its level at every
    5 ms step where the source has no Pitch, and from its 20 ms readings where it has one.  A step counts for a band
    unless a later sound lies over the source there (over that band, with by_band)."""
    fe = N.events(s, src, by_band)
    lev, a = step_bands(src), src["start"]
    for r in s["stretches"]:
        if "pitch" in r["channels"]:
            i = int(round(r["time"] / A.STEP)) - a
            lev[:, i:i + int(round(r["_len"] / A.STEP))] = np.array([np.nan if v is None else v for v in r["channels"]["bands"]])[:, None]
    for b in range(NB):
        rows, name = A.BAND_OF == b, "band_%d" % (b + 1)
        fake = [{"time": round((a + i) * A.STEP, 3), "locus": N.NOWHERE,
                 "channels": {"bands": [None] * b + [None if np.isnan(v) else int(v)]},
                 "_clean": (not src["covered"][rows, a + i].any()) if by_band else bool(src["clean"][a + i])} for i, v in enumerate(lev[b])]
        got = A.feature_events({"stretches": fake, "start": s["start"], "stop": s["stop"]})["features"].get(name)
        fe["features"].pop(name, None)
        if got:
            fe["features"][name] = got
    return fe


def series(items, n, log=False):
    """A Feature's value at every 5 ms step from its events, as A.value_at gives it; nan where it is absent."""
    out = np.full(n, np.nan)
    for it in items:
        i0 = int(np.ceil(it["time"] / A.STEP - 1e-6))
        i1 = min(int(np.ceil((it["time"] + it["duration"]) / A.STEP - 1e-6)), n)
        if i1 > i0:
            f = (np.arange(i0, i1) * A.STEP - it["time"]) / it["duration"] if it["duration"] else 0.0
            out[i0:i1] = it["from"] * (it["to"] / it["from"]) ** f if log else it["from"] + (it["to"] - it["from"]) * f
    return out


def rebuilt(fe):
    """Readings made from one source's events alone, in the shape generate() takes: 5 ms long where the source has
    no Pitch, and up to 20 ms long where it has one, with the Pitch given step by step."""
    a, b = int(round(fe["start"] / A.STEP)), int(np.ceil(fe["stop"] / A.STEP - 1e-6))
    v = {k: series(items, b, A.kind_of(k) in A.PERCENT) for k, items in fe["features"].items()}
    at = lambda k, s: None if k not in v or np.isnan(v[k][s]) else float(v[k][s])
    row = lambda stem, s: [at("%s_%d" % (stem, i + 1), s) for i in range(NB)]
    recs, s = [], a
    while s < b:
        voiced = at("pitch", s) is not None
        e = s + 1
        while voiced and e < b and e - s < 4 and at("pitch", e) is not None:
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


# ---------- 2: the tone kept running ----------
def tone_kept_running(found, reach=6):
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
            if abs(when[j] - when[i]) <= reach + (len(np.atleast_1d(recs[j]["channels"]["pitch"])) if j < i else 0):
                ch = r["channels"]
                ch["pitch"], ch["harmonicity"] = ends[j][0 if j > i else 1], 0.0
                ch["follows"] = [None if x is None else 0.0 for x in ch["bands"]]
    return out


# ---------- the ways, each one change more ----------
WAYS = ["clip 10", "1: levels at every step where there is no Pitch", "1 and 2: the tone kept running", "1, 2 and 3: a source goes on"]


def ways(name, only=None):
    """(recording, samples of silence in front, {way: (sound, events a second by kind, share of the power sources hold)})."""
    out = {}
    for going_on in (False, True):
        if only is not None and not set(only) & set(WAYS[3:] if going_on else WAYS[:3]):
            continue
        lr, H, new, lead, use, real = load(name, going_on)
        dur, steps = lr.shape[1] / FS, lr.shape[1] // SPS
        secs = dur - lead / FS
        held = sum(src["power"].mean(0) for src in H.sources).sum() / H.P.mean(0).sum()
        was, A.TOL["follows"] = A.TOL["follows"], R.FOLLOWS_TOL
        try:
            old = [] if going_on else [N.events(s, H.sources[s["_source"]], real) for s in new]
            fine = [events(s, H.sources[s["_source"]], real) for s in new]
        finally:
            A.TOL["follows"] = was
        count = lambda fes: {k: sum(A.count_events(fe).get(k, 0) for fe in fes) / secs for k in ("band", "pitch")} | {"all": sum(sum(A.count_events(fe).values()) for fe in fes) / secs}
        use5 = tuple(k for k in use if k != "rise_time")
        gen = lambda found, u, keep: A.generate((tone_kept_running if keep else (lambda f: f))(Z.split_tones(R.checked_by_listening(found, dur, u), dur)), dur, u)
        todo = ([(WAYS[3], [rebuilt(fe) for fe in fine], use5, True, count(fine))] if going_on else
                [(WAYS[0], [Z.rebuilt(fe, steps) for fe in old], use, False, count(old)), (WAYS[1], [rebuilt(fe) for fe in fine], use5, False, count(fine)),
                 (WAYS[2], [rebuilt(fe) for fe in fine], use5, True, count(fine))])
        for label, found, u, keep, c in todo:
            if only is None or label in only:
                out[label] = (gen(found, u, keep), c, held, N.told(found, steps))
    return lr, lead, out


def measure(name):
    lr, lead, made = ways(name, only=(WAYS[0], WAYS[3]))
    P = T.cell_power(lr)[:, lead // SPS:]
    out = ["\n%s" % name.replace("-from-switch-on", "")]
    for label, (y, count, held, _) in made.items():
        Q = T.cell_power(y)[:, lead // SPS:]
        m = min(P.shape[1], Q.shape[1])
        out.append("  %-48s from the recording %4.1f dB at 5 ms, %4.1f dB at 20 ms; events a second %5.0f (band levels %5.0f); sources hold %3.0f%% of the power"
                   % (label, distance(P[:, :m], Q[:, :m], 1), distance(P[:, :m], Q[:, :m], 4), count["all"], count["band"], 100 * held))
    if name.startswith("city-street"):                 # the siren swings between the bands 1,008-1,270 Hz and 1,270-1,600 Hz
        lo, hi, a, b = A.BAND_OF == 10, A.BAND_OF == 11, int(2.7 / A.STEP), int(10.0 / A.STEP)
        swing = lambda Q: (M.db(Q[hi].sum(0)) - M.db(Q[lo].sum(0)))[a:b]
        ref = swing(P)
        out.append("  the siren, 2.7 to 10 s: the upper band's level minus the lower band's, step by step.  In the recording it swings %.1f dB (RMS)." % ref.std())
        rows = {"recording": ref}
        for label, (y, _, _, _) in made.items():
            q = swing(T.cell_power(y)[:, lead // SPS:])
            rows[label] = q
            out.append("  %-48s swings %.1f dB; goes with the recording's swing %.2f (1 is exactly)" % (label, q.std(), np.corrcoef(ref[:len(q)], q[:len(ref)])[0, 1]))
        out.append("  3.00 to 3.20 s, that difference in dB at every 5 ms step:")
        for label in ("recording", WAYS[0], WAYS[3]):
            out.append("    %-30s %s" % (label[:30], " ".join("%3.0f" % v for v in rows[label][int(0.3 / A.STEP):int(0.5 / A.STEP)])))
    return "\n".join(out)


def make(name):
    """Clip 11 of the comparison page, and its facts beside those of the clip it is to be compared with."""
    lr, lead, made = ways(name, only=(WAYS[3],))
    y, count, held, _ = made[WAYS[3]]
    one = T.read_wav("%s/trial-steps-%s-1-recorded.wav" % (M.SND, name))[0]
    scale = np.abs(one).max() / np.abs(lr[:, lead:]).max() / 0.9    # the gain the other clips of this sound were given (write_wav adds its own 0.9)
    y = y[:, lead:] * scale
    top = float(np.abs(y).max())
    # A few samples of a sharp click may pass full scale (three in the stairwell).  They are held at full scale:
    # turning the whole clip down for them would make it quieter than the other clips of its sound.
    assert (np.abs(y).max(0) > 1.0).sum() < 50, "too much of the clip is over full scale to limit"
    M.write_wav("trial-steps-%s-%s.wav" % (name, LABEL), np.clip(y, -1.0, 1.0))
    P = T.cell_power(one)
    rows = []
    before = R.CLIPS[0] if name in R.VOICES else N.LABEL
    if not os.path.exists("%s/trial-steps-%s-%s.wav" % (M.SND, name, before)):
        before = "1-recorded"                          # a sound with no earlier trial clip: only the printed line differs
    for label in (before, LABEL):
        Q = T.cell_power(T.read_wav("%s/trial-steps-%s-%s.wav" % (M.SND, name, label))[0])
        m = min(P.shape[1], Q.shape[1])
        rows.append("%.1f dB at 5 ms and %.1f dB at 20 ms" % (distance(P[:, :m], Q[:, :m], 1), distance(P[:, :m], Q[:, :m], 4)))
    return (("%-20s from the recording: clip %s %s, clip " + LABEL.split("-")[0] + " %s; events a second %d (band levels %d); sources hold %.0f%% of the power; top %.2f")
            % (name.replace("-from-switch-on", ""), before.split("-")[0], rows[0], rows[1], count["all"], count["band"], 100 * held, top))


def look(name, t0, t1, bands=()):
    lr, lead, made = ways(name, only=(WAYS[0], WAYS[3]))
    P = [T.cell_power(lr)] + [T.cell_power(y) for y, _, _, _ in made.values()]
    told = [f for _, _, _, f in made.values()]
    pick = lambda Q, s: 10 * np.log10((Q[np.isin(A.BAND_OF, bands), s] if bands else Q[:, s]).sum() + 1e-12) + 93
    print("%s, %.2f to %.2f s%s: level as the ear hears it, in dB" % (name, t0, t1, " in bands %s" % (bands,) if bands else ""))
    print("    time  recording   clip 10   all three changes   Pitch told (clip 10, all three)")
    for s in range(int(t0 / A.STEP) + lead // SPS, int(t1 / A.STEP) + lead // SPS):
        print("  %6.3f  %9.1f  %8.1f  %18.1f   %5.0f %5.0f" % (s * A.STEP - lead / FS, pick(P[0], s), pick(P[1], s), pick(P[2], s), told[0][s], told[1][s]))


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "measure":
        if "every-band-at-5-ms" in sys.argv:           # for comparison: no band read over more than one step
            sys.argv.remove("every-band-at-5-ms")
            FITTED = False
        jobs = sys.argv[2:] or ["woman-sentence-1", "man-sentence-3", "made-up-knocks", "made-up-hum"]
        with Pool(len(jobs)) as pool:
            for text in pool.map(measure, jobs, chunksize=1):
                print(text)
    elif mode == "make":
        jobs = sys.argv[2:] or list(Z.SOUNDS)
        with Pool(len(jobs)) as pool:
            for text in pool.map(make, jobs, chunksize=1):
                print(text)
    elif mode == "check-noise-inside":
        # A made-up source asked for one loud band of noise and nothing else: how much of what is made lies outside the band.
        band, dur = 11, 1.0
        rec = lambda t: {"time": t, "locus": N.NOWHERE, "channels": {"bands": [70.0 if k == band else None for k in range(NB)], "harmonicity": 0.0}}
        src = [{"stretches": [rec(0.1)], "stop": 0.9}]
        f = np.fft.rfftfreq(int(dur * FS), 1 / FS)
        out = (f < A.BAND_EDGES[band]) | (f >= A.BAND_EDGES[band + 1])
        share = []
        for gen in (_generate, generator_with_noise_out_of_other_bands()):
            P = (np.abs(np.fft.rfft(gen(src, dur, ("bands",)), axis=1)) ** 2).sum(0)
            share.append(P[out].sum() / P.sum())
            print("share of the made sound outside the band: %.4f; level made %.1f dB" % (share[-1], 10 * np.log10(P.sum()) ))
        assert share[0] > 0.05, "the page's generator puts noise outside the band (this is the fault)"
        assert share[1] < 0.001, "with the change the noise stays inside the band"
        tone = [{"stretches": [dict(rec(0.1), channels={"bands": [70.0 if k == band else None for k in range(NB)], "harmonicity": 1.0, "pitch": 1400.0,
                                                          "follows": [1.0 if k == band else None for k in range(NB)]})], "stop": 0.9}]
        a, b = (gen(tone, dur, ("bands", "pitch", "harmonicity", "follows")) for gen in (_generate, generator_with_noise_out_of_other_bands()))
        assert np.abs(a - b).max() < 1e-9 * np.abs(a).max() + 1e-12, "a tone is made exactly as before"
        low = [{"stretches": [{"time": 0.1, "locus": N.NOWHERE, "channels": {"bands": [70.0 if k == 0 else None for k in range(NB)], "harmonicity": 0.0}}], "stop": 0.9}]
        P = (np.abs(np.fft.rfft(generator_with_noise_out_of_other_bands()(low, dur, ("bands",)), axis=1)) ** 2).sum(0)
        assert P[f >= A.BAND_EDGES[1]].sum() < 0.001 * P.sum() and P[f < A.BAND_EDGES[0]].sum() > 0.01 * P.sum(), "the lowest band keeps its lower side and stays out of the band above"
        print("ok")
    elif mode in ("make-11n", "make-12"):
        {"make-11n": clip_11_with_other_noise, "make-12": clip_12}[mode]()
        jobs = sys.argv[2:] or list(Z.SOUNDS)
        with Pool(min(8, len(jobs))) as pool:
            for text in pool.map(make, jobs, chunksize=1):
                print(text)
    elif mode == "look":
        look(sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), tuple(int(b) for b in sys.argv[5:]))
