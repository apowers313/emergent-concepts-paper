"""A trial, not part of the page: the Pitch read over a stretch that fits its own period.

On the page the Pitch of a source is read once every 20 ms from those 20 ms alone, whatever its period: barely two
periods of a man's voice, less than two of a 72 Hz note, twenty of a 1,000 Hz tone that may have moved a third of
an octave in that time.  Here every delay is compared over its own stretch: `periods` times the delay, centered
on the moment being read.  With four periods a 100 Hz voice is read over 40 ms and a 1,000 Hz tone over 4 ms.
The Pitch is read at every 5 ms step of the ear, not once per 20 ms reading.  A delay is tried only once the
source has sounded for that many of it.

The ear holds every channel back by its own time, 15 ms at 100 Hz and 2 ms at 2,000 Hz, so a Pitch read from the
channels as they come out is the pitch of some 10 ms earlier.  Sound generated from the Features puts the levels
back in time (it runs the ear's filters backward) and left the Pitch late.  Here every channel is moved earlier by
its own time before the Pitch is read.

What a nerve fiber can follow of each channel is as on the page (the positive half of the wave, smoothed above
1,200 Hz), and so are the delays tried (60 to 1,300 Hz), the weights of the channels, and the rule that picks the
period (the first clear peak, at least 0.5 for a Pitch).  One thing differs besides the stretch: the level under
the wave is taken away by a filter (slower than 50 Hz) and not by subtracting the mean of the 20 ms.

Run from the page folder:
  python3 sound-trials/pitch_over_its_own_periods.py known     made-up sounds whose pitch is known at every moment
  python3 sound-trials/pitch_over_its_own_periods.py voices    the two voices against the pitch followed closely
  python3 sound-trials/pitch_over_its_own_periods.py places    the stairwell's low note, the street's horn and siren, and Pitches read in noise
  python3 sound-trials/pitch_over_its_own_periods.py voice-clips   the two voices' clips made in memory: how well they repeat at the recorded period
  python3 sound-trials/pitch_over_its_own_periods.py make      clip 9 of the comparison page for every sound, then the checks of the files
"""
import copy
import sys
from multiprocessing import Pool

import numpy as np
from scipy import signal

sys.path.insert(0, ".")
sys.path.insert(0, "sound-trials")
import audio_events as A
import make_audio_examples as M
import make_audio_tests as T
import tone_in_each_band_trial as Z                    # Z._measure, Z._repeats: the page's own; Z.measure: with the look-back of the Tone trial
from close_pitch_trial import SHOULD, SHOULD_NOT, close_pitch
from heard_from_switch_on import LEAD, heard
from sound_step_comparisons import one_value

FS, SPS, NCH = 16000, M.SPS, M.N_CH
LAGS = np.arange(int(FS / 1300.0), int(FS / 60.0) + 1)
UNDER = signal.butter(2, 50.0, "highpass", fs=FS, output="sos")
PERIODS = 4.0                                          # four periods: fewest Pitches read in low noise without losing the man's voice (`known`, `voices`)
LABEL = "9-events-with-the-pitch-read-over-four-of-its-periods"
NOWHERE = dict({k: 0.0 for k in A.PLACE}, direction_by_band=[])
# How long each channel of the ear holds a sound back, in samples: the middle of its answer to a click (15 ms at
# 100 Hz, 2 ms at 2,000 Hz), and a third of a millisecond more in the smoothing.
_CLICK = M.ear(np.concatenate([[1.0], np.zeros(FS // 4 - 1)])) ** 2
LATE = np.round((_CLICK * np.arange(_CLICK.shape[1])).sum(1) / _CLICK.sum(1)).astype(int) + 5


def pick(total, lags):
    """The page's rule: the first clear peak of the summed comparison.  Returns (index, delay in samples, height) or None."""
    low = np.nonzero(total < 0.3)[0]                   # skip the first slope down from "no delay at all"
    if len(low) == 0 or low[0] >= len(total) - 2:
        return None
    best = total[low[0]:].max()
    k = low[0] + int(np.argmax(total[low[0]:]))
    for j in range(low[0] + 1, len(total) - 1):        # the first clear peak, not a later multiple of it
        if total[j] >= 0.9 * best and total[j] >= total[j - 1] and total[j] >= total[j + 1]:
            k = j
            break
    a, b, c = total[k - 1], total[k], total[min(k + 1, len(total) - 1)]
    return k, lags[k] + (0.5 * (a - c) / (a - 2 * b + c) if abs(a - 2 * b + c) > 1e-12 else 0.0), float(np.clip(b, 0.0, 1.0))


def read_pitch(H, src, periods=PERIODS, in_step=True, share=None, lone=False, fmax=1300.0, follow=None):
    """One source at every 5 ms step it spans: (Pitch in Hz or 0, how much of the sound repeats, and for each
    channel how much of what the nerve can follow of it repeats at that Pitch).  With in_step every channel is
    first moved earlier by the time the ear holds it back, so that a step's Pitch is the pitch of the sound that
    reached the microphones in that step.  With `share` the last of the three is read over that many periods and
    not over `periods`: over two, one period is compared with the next and with nothing further away.  With
    `lone` a Pitch that stands more than 20% away from both its neighbors for a single step, while they agree
    with each other, is given their value: every step is read from four periods of sound, most of which it
    shares with the steps beside it, so such a step is an error of the reading and not a turn of the sound.
    `fmax` and `follow` are for one test only: the highest Pitch tried, and the smoothing that stands for what
    a nerve fiber can follow (as M._FOLLOW, 1,200 Hz)."""
    LAGS = np.arange(int(FS / fmax), int(FS / 60.0) + 1)
    follow = M._FOLLOW if follow is None else follow
    a, b = src["start"], src["stop"]
    S, n_all = b - a, (b - a) * SPS
    chans = np.nonzero(src["own"][:, a:b].any(1))[0]
    pitch, strength, at = np.zeros(S), np.zeros(S), np.zeros((NCH, S))
    if len(chans) == 0:
        return pitch, strength, at
    pad, more = min(a * SPS, 480), int(LATE.max()) if in_step else 0
    raw = np.maximum(H.bands[:, chans, a * SPS - pad:b * SPS + more], 0)
    raw = np.concatenate([raw, np.zeros(raw.shape[:2] + (pad + n_all + more - raw.shape[2],))], -1)
    fine = signal.sosfilt(UNDER, signal.sosfilt(follow, raw, axis=-1), axis=-1)[..., pad:]
    raw = signal.sosfilt(UNDER, raw, axis=-1)[..., pad:]
    g = np.repeat(src["own"][chans, a:b], SPS, axis=1)
    g = np.concatenate([g, np.zeros((len(chans), more))], -1)[None]
    x, y = fine * g, raw * g
    if in_step:                                        # every channel as it was `LATE` earlier: the channels back in step
        x, y = (np.stack([v[:, i, d:d + n_all] for i, d in enumerate(LATE[chans])], 1) for v in (x, y))
    zero = np.zeros(x.shape[:2] + (1,))
    e, ex = (np.concatenate([zero, np.cumsum(v ** 2, -1)], -1) for v in (y, x))
    mid = np.arange(S) * SPS + SPS // 2
    span = np.round(periods * LAGS).astype(int)
    nv = int((span <= n_all).sum())                    # the source has not sounded long enough for the longer delays
    if nv < 4:
        return pitch, strength, at
    R = np.zeros((len(chans), S, nv), np.float32)
    span2 = span if share is None else np.round(share * LAGS).astype(int)
    R2 = R if share is None else np.zeros_like(R)
    for i in range(nv):
        L = int(LAGS[i])
        cp = np.concatenate([zero, np.cumsum(x[..., :-L] * x[..., L:], -1)], -1)
        for out, n in ((R, int(span[i])),) + (() if share is None else ((R2, int(span2[i])),)):
            lo = np.clip(mid - n // 2, 0, n_all - n)
            hi = lo + n
            den = np.sqrt((e[..., hi - L] - e[..., lo]) * (e[..., hi] - e[..., lo + L]))
            out[:, :, i] = ((cp[..., hi - L] - cp[..., lo]) / (den + 1e-12)).mean(0)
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
        n = int(span2[k])
        lo = int(np.clip(mid[s] - n // 2, 0, n_all - n))
        kept = (ex[..., lo + n] - ex[..., lo]) / (e[..., lo + n] - e[..., lo] + 1e-12)      # how much of each channel the nerve can follow at all
        at[chans, s] = (R2[:, s, k][None] / (kept + 1e-12) * (kept > 1e-3)).mean(0)
    pitch[strength < 0.5] = 0.0
    if lone:
        far = lambda a, b: abs(np.log2(a / b)) > np.log2(1.2)
        for s in range(1, S - 1):
            a, b, c = pitch[s - 1], pitch[s], pitch[s + 1]
            if a > 0 and b > 0 and c > 0 and far(b, a) and far(b, c) and not far(a, c):
                pitch[s] = np.sqrt(a * c)
    return pitch, strength, at


def of_readings(found, steps):
    """The Pitch of 20 ms readings at every 5 ms step (0 where none), and the power of the source that gave it."""
    f0 = np.zeros(steps)
    for s in found:
        recs = s["stretches"]
        for i, r in enumerate(recs):
            s0 = int(round(r["time"] / A.STEP))
            s1 = min(int(round((recs[i + 1]["time"] if i + 1 < len(recs) else s["stop"]) / A.STEP)), steps)
            f0[s0:s1] = r["channels"].get("pitch") or 0.0
    return f0


def of_steps(H, steps, **k):
    """The Pitch read step by step, for the loudest source at every step."""
    f0, top = np.zeros(steps), np.zeros(steps)
    for src in H.sources:
        p = read_pitch(H, src, **k)[0]
        lev = src["power"].mean(0).sum(0)[src["start"]:src["stop"]]
        on = lev > top[src["start"]:src["stop"]]
        f0[src["start"]:src["stop"]][on], top[src["start"]:src["stop"]][on] = p[on], lev[on]
    return f0


def told(found, steps):
    """The Pitch the generator is told at every 5 ms step, from readings whose Pitch may be one value or one a step."""
    f0 = np.zeros(steps)
    for s in found:
        recs = s["stretches"]
        for i, r in enumerate(recs):
            s0 = int(round(r["time"] / A.STEP))
            s1 = min(int(round((recs[i + 1]["time"] if i + 1 < len(recs) else s["stop"]) / A.STEP)), steps)
            if "pitch" in r["channels"] and s1 > s0:
                f0[s0:s1] = np.atleast_1d(r["channels"]["pitch"])[:s1 - s0] if np.ndim(r["channels"]["pitch"]) else r["channels"]["pitch"]
    return f0


def page_readings(H):
    A.measure, A.repeats = Z._measure, Z._repeats
    try:
        return A.follow(H)
    finally:
        A.measure, A.repeats = Z.measure, Z.repeats


def held_steps(H, steps):
    held = np.zeros(steps, bool)
    for src in H.sources:
        held[src["start"]:src["stop"]] |= src["own"][:, src["start"]:src["stop"]].any(0)
    return held


def score(f0, truth, held):
    """(steps judged, share with the Pitch within 3% of the truth, share with no Pitch, share an octave off, the
    lateness in ms at which the Pitch fits the truth best).  The ear itself delays a sound by 2 to 13 ms, more in
    its low channels, so a sliding pitch is compared with the truth of up to 30 ms earlier."""
    best = None
    for d in range(7):
        was = np.concatenate([np.zeros(d), truth[:len(truth) - d]])
        on = (was > 0) & held
        if on.any():
            r = f0[on] / was[on]
            got = (int(on.sum()), float((np.abs(r - 1) <= 0.03).mean()), float((f0[on] == 0).mean()),
                   float(((np.abs(r / 2 - 1) <= 0.06) | (np.abs(r * 2 - 1) <= 0.06)).mean()), 5 * d)
            got += (got[1] if best is None else best[5],)
            best = got if best is None or got[1] > best[1] else best
    return best or (0, 0.0, 0.0, 0.0, 0, 0.0)


# ---------- made-up sounds whose pitch is known ----------
def stack(f0):
    """Overtones of a pitch given sample by sample, each 1/k as strong, up to 6,000 Hz."""
    phase = 2 * np.pi * np.cumsum(f0) / FS
    x = sum(np.cos(k * phase) / k * (k * f0 < 6000) for k in range(1, int(6000 / f0.min()) + 1))
    return M.ramp(0.1 * x / np.sqrt(np.mean(x ** 2)), 10)


def known_sounds():
    t = np.arange(int(1.4 * FS)) / FS
    out = {"steady %g Hz" % f: np.full(len(t), float(f)) for f in (62, 72.5, 85, 100, 125, 160, 220, 400, 700, 1000, 1250)}
    wave = lambda mid, depth, rate: mid * 2 ** (depth * np.sin(2 * np.pi * rate * t))
    tri = lambda lo, hi, sec: lo * (hi / lo) ** (np.abs(((t / sec) % 2) - 1))
    out.update({"low voice sliding slowly, 85 to 118 Hz": wave(100.0, 0.24, 1.0), "low voice sliding fast, 85 to 118 Hz": wave(100.0, 0.24, 3.3),
                "high voice sliding slowly, 185 to 260 Hz": wave(220.0, 0.24, 1.0), "high voice sliding fast, 185 to 260 Hz": wave(220.0, 0.24, 3.3),
                "tone sweeping 600 to 900 Hz in 70 ms": tri(600.0, 900.0, 0.07), "tone sweeping 1,000 to 1,250 Hz in 35 ms": tri(1000.0, 1250.0, 0.035)})
    return out


NOISES = {"noise, 100 to 6,500 Hz": (100.0, 6500.0), "noise, 100 to 500 Hz": (100.0, 500.0), "noise, 500 to 2,000 Hz": (500.0, 2000.0)}
WAYS = [("page: 20 ms", None), ("trial: 20 ms, 40 ms for long periods", None), ("4 periods, channels as the ear gives them", (4.0, False))] + \
       [("%g periods, channels back in step" % p, (p, True)) for p in (2.0, 3.0, 4.0, 6.0)]
PLAYED = ["page: as its events are played, with slides", "4 periods, channels back in step: as its events are played"]


def known(job):
    name, f0 = job
    lead = int(0.2 * FS)
    if f0 is None:
        lo, hi = NOISES[name]
        x = M.ramp(0.1 * (lambda v: v / np.sqrt(np.mean(v ** 2)))(M.noise(1.4, lo, hi, seed=3)), 10)
        truth_s = np.zeros(len(x))
    else:
        x, truth_s = stack(f0), f0
    lr = T.mics([(np.concatenate([np.zeros(lead), x, np.zeros(lead)]), 0.0, 1.5)])[0]
    H = A.hear(lr)
    steps = lr.shape[1] // SPS
    truth = np.zeros(steps)
    k = np.arange(steps) * SPS + SPS // 2 - lead - int(round(1.5 / M.SOUND_SPEED * FS))      # the sound takes 4 ms to reach the microphones
    ok = (k >= 0) & (k < len(truth_s))
    truth[ok] = truth_s[k[ok]]
    held = held_steps(H, steps)
    rows = []
    for label, par in WAYS:
        if par is None:
            f = of_readings(page_readings(H) if label.startswith("page") else A.follow(H), steps)
        else:
            f = of_steps(H, steps, periods=par[0], in_step=par[1])
        if f0 is None:
            rows.append((int(held.sum()), float((f[held] > 0).mean()) if held.any() else 0.0))
        else:
            rows.append(score(f, truth, held))
    if f0 is not None:                                 # after the events: what the generator is told
        from sound_step_comparisons import sliding
        S = A.follow(H)
        for found in ([sliding(A.feature_events(s), steps) for s in page_readings(H)],
                      [Z.rebuilt(events(s, H.sources[s["_source"]], False), steps) for s in with_new_pitch(H, S)]):
            rows.append(score(told(found, steps), truth, held))
    else:
        rows += [(0, float("nan"))] * 2
    return name, rows


def known_report():
    jobs = list(known_sounds().items()) + [(n, None) for n in NOISES]
    with Pool(len(jobs)) as pool:
        res = pool.map(known, jobs, chunksize=1)
    print("Share of the 5 ms steps a source is sounding in which the Pitch is within 3% of the known pitch.  For noise: share with any Pitch.")
    print("%-44s %s" % ("", " ".join("%7s" % ("way %d" % (i + 1)) for i in range(len(WAYS) + len(PLAYED)))))
    for name, rows in res:
        print("%-44s %s" % (name, " ".join("%6.0f%%" % (100 * r[1]) for r in rows)))
        if name not in NOISES and not name.startswith("steady"):
            print("%-44s %s" % ("    ms late at which it fits best", " ".join("%7d" % r[4] for r in rows)))
            print("%-44s %s" % ("    share within 3% with no lateness", " ".join("%6.0f%%" % (100 * r[5]) for r in rows)))
    tones = [rows for name, rows in res if name not in NOISES]
    print("%-44s %s" % ("all the sounds with a pitch", " ".join("%6.0f%%" % (100 * np.mean([r[i][1] for r in tones])) for i in range(len(WAYS) + len(PLAYED)))))
    print("%-44s %s" % ("... with no Pitch at all", " ".join("%6.0f%%" % (100 * np.mean([r[i][2] for r in tones])) for i in range(len(WAYS)))))
    print("%-44s %s" % ("... an octave off", " ".join("%6.0f%%" % (100 * np.mean([r[i][3] for r in tones])) for i in range(len(WAYS)))))
    for i, label in enumerate([w[0] for w in WAYS] + PLAYED):
        print("  way %d: %s" % (i + 1, label))


# ---------- the two voices ----------
def voice(job):
    title, key = job
    x, phones = T.sentence(*key)
    lr = T.mics([(x, 0.0, 1.5)])[0]
    H = A.hear(lr)
    steps = lr.shape[1] // SPS
    careful, held = close_pitch(lr.mean(0)), held_steps(H, steps)
    t = (np.arange(steps) + 0.5) * A.STEP - 0.004
    kind = np.zeros(steps, int)
    for a, b, p in phones:
        kind[(t >= a) & (t < b)] = 1 if p in SHOULD else 2 if p in SHOULD_NOT else 0
    near = np.convolve((kind == 1) | (careful > 0), np.ones(13), "same") > 0
    deep = (kind == 2) & ~near
    out = ["\n%s: %d steps where the voice is voiced and a source sounds, %d steps in sounds made without the voice, %d of them 30 ms or more from any voiced sound"
           % (title, int(((careful > 0) & held).sum()), int(((kind == 2) & held).sum()), int((deep & held).sum()))]
    for label, par in WAYS:
        f = (of_readings(page_readings(H) if label.startswith("page") else A.follow(H), steps) if par is None
             else of_steps(H, steps, periods=par[0], in_step=par[1]))
        n, ok, none, octave, late, now = score(f, careful, held)
        out.append("  %-42s on time %3.0f%%; within 3%% %3.0f%% (%2d ms late), no Pitch %3.0f%%, an octave off %2.0f%%; a Pitch in %3.0f%% of the steps made without the voice, %3.0f%% of those 30 ms or more from any voiced sound"
                   % (label, 100 * now, 100 * ok, late, 100 * none, 100 * octave, 100 * (f[(kind == 2) & held] > 0).mean(), 100 * (f[deep & held] > 0).mean()))
    f = of_steps(H, steps)
    bad = np.nonzero(deep & held & (f > 0))[0]
    name_at = lambda i: next((p for a, b, p in phones if a <= t[i] < b), "?")
    out.append("  4 periods, in step: a Pitch 30 ms or more from any voiced sound at " + ", ".join("%.3f s in '%s' %d Hz" % (i * A.STEP, name_at(i), f[i]) for i in bad))
    return "\n".join(out)


# ---------- the new Pitch in the readings and the events of a source ----------
def with_new_pitch(H, S, **k):
    """The 20 ms readings of every source with the Pitch read step by step: a reading has a Pitch if half its
    steps have one, and then holds one value for each 5 ms step.  Harmonicity and the share of each band that
    follows the Pitch come from the same reading."""
    out = []
    for s in S:
        src = H.sources[s["_source"]]
        p, strength, at = read_pitch(H, src, **k)
        pw = src["power"].mean(0)
        recs = copy.deepcopy(s["stretches"])
        for i, r in enumerate(recs):
            ch = r["channels"]
            s0 = int(round(r["time"] / A.STEP))
            n = int(round(r["_len"] / A.STEP))
            s1 = int(round((recs[i + 1]["time"] if i + 1 < len(recs) else s["stop"]) / A.STEP))      # generate() plays a reading until the next one
            a = s0 - src["start"]
            mine, on = p[a:a + n], np.nonzero(p[a:a + n] > 0)[0]
            ch["harmonicity"] = round(float(strength[a:a + n].mean()), 2)
            ch.pop("pitch", None)
            ch.pop("follows", None)
            if 2 * len(on) >= len(mine) > 0:
                near = on[np.abs(np.arange(s1 - s0)[:, None] - on[None]).argmin(1)]
                ch["pitch"] = mine[near]
                w = pw[:, s0:s0 + n].mean(1)
                fb = A.band_sum(at[:, a:a + n][:, on].mean(1) * w) / (A.band_sum(w) + 1e-30)
                ch["follows"] = [round(float(np.clip(v, 0, 1)), 1) if lev is not None else None for v, lev in zip(fb, ch["bands"])]
        out.append(dict(s, stretches=recs))
    return out


def events(s, src, by_band):
    """Each Feature's events for one source, as in the Tone trial, with the Pitch's events made from its value at
    every 5 ms step and not from one value per 20 ms reading."""
    fe = Z.events(dict(s, stretches=one_value(copy.deepcopy(s["stretches"]))), src, by_band)
    fe["features"].pop("pitch", None)
    fake = []
    for r in s["stretches"]:
        s0, p = int(round(r["time"] / A.STEP)), r["channels"].get("pitch")
        for j in range(int(round(r["_len"] / A.STEP))):
            ch = {"bands": []} if p is None else {"bands": [], "pitch": round(float(p[j]), 1)}
            fake.append({"time": round((s0 + j) * A.STEP, 3), "channels": ch, "locus": NOWHERE, "_clean": r["_clean"]})
    got = A.feature_events({"stretches": fake, "start": s["start"], "stop": s["stop"]})["features"].get("pitch")
    if got:
        fe["features"]["pitch"] = got
    return fe


def clips_of_voice(name):
    """The ladder measure of sound-trials/extraction_or_generation.py for clips made in memory with the new Pitch."""
    import extraction_or_generation as X
    lr, H, S, lead, use = Z.sound(name)
    dur, steps = lr.shape[1] / FS, lr.shape[1] // SPS
    careful = close_pitch(lr.mean(0))
    W = Z.with_tones(H, S)
    gen = lambda found: A.generate(Z.split_tones(found, dur), dur, use)
    from_events = lambda found: [Z.rebuilt(events(s, H.sources[s["_source"]], False), steps) for s in found]
    new = with_new_pitch(H, W)
    count = lambda found: sum(len(events(s, H.sources[s["_source"]], False)["features"].get("pitch", [])) for s in found)
    old = sum(len(Z.events(s, H.sources[s["_source"]], False)["features"].get("pitch", [])) for s in W)
    rows = [X.row(label, X.clip(name, label), careful) for label in ("1-recorded", "4b-with-the-pitch-followed-closely",
                                                                     "5c-with-a-tone-read-in-each-band", "8-events-with-a-tone-read-in-each-band")]
    rows += [X.row("readings, new Pitch, channels as the ear gives them", gen(with_new_pitch(H, W, in_step=False)), careful)]
    rows += [X.row("readings, new Pitch at every 5 ms step", gen(new), careful),
             X.row("events, new Pitch at every 5 ms step", gen(from_events(new)), careful)]
    return "\n".join(["\n%s" % X.VOICES[name], X.HEAD] + rows
                     + ["  events of the Pitch: clip 8 %d, new %d" % (old, count(new))])


# ---------- the clips ----------
def make(name):
    """Clip 9: as clip 8 of the Tone trial, with the new Pitch.  Returns the facts of clips 8 and 9 side by side."""
    from quality_steps import distance
    lr, H, S, lead, use = Z.sound(name)
    dur, steps = lr.shape[1] / FS, lr.shape[1] // SPS
    real = Z.SOUNDS[name][0] == "real-on"
    W = Z.with_tones(H, S)
    was = [Z.events(s, H.sources[s["_source"]], real) for s in W]
    now = [events(s, H.sources[s["_source"]], real) for s in with_new_pitch(H, W)]
    y = A.generate(Z.split_tones([Z.rebuilt(fe, steps) for fe in now], dur), dur, use)
    one = T.read_wav("%s/trial-steps-%s-1-recorded.wav" % (M.SND, name))[0]
    scale = np.abs(one).max() / np.abs(lr[:, lead:]).max() / 0.9    # the gain the other clips of this sound were given (write_wav adds its own 0.9)
    y = y[:, lead:] * scale
    top = float(np.abs(y).max())
    M.write_wav("trial-steps-%s-%s.wav" % (name, LABEL), y / max(1.0, top))
    secs = dur - lead / FS
    count = lambda fes, kind=None: sum(v for fe in fes for k, v in A.count_events(fe).items() if kind in (None, k))
    P = T.cell_power(one)
    rows = []
    for label in (Z.EVENTS, LABEL):
        Q = T.cell_power(T.read_wav("%s/trial-steps-%s-%s.wav" % (M.SND, name, label))[0])
        m = min(P.shape[1], Q.shape[1])
        rows.append("%.1f dB" % distance(P[:, :m], Q[:, :m], 4))
    return ("%-34s events a second %5.0f -> %5.0f (of the Pitch %4.0f -> %4.0f); from the recording, clip 8 %s, clip 9 %s; top %.2f"
            % (name.replace("-from-switch-on", ""), count(was) / secs, count(now) / secs, count(was, "pitch") / secs, count(now, "pitch") / secs, rows[0], rows[1], top))


def files_of_voice(name):
    import extraction_or_generation as X
    careful = close_pitch(X.clip(name, "1-recorded").mean(0))
    return "\n".join(["\n%s: the files on disk" % X.VOICES[name], X.HEAD]
                     + [X.row(label, X.clip(name, label), careful) for label in ("1-recorded", "4b-with-the-pitch-followed-closely", Z.EVENTS, LABEL)])


# ---------- real places ----------
WINDOWS = {"hallway": [("the low note, 3.0 to 3.8 s", 3.0, 3.8, 72.5)],
           "street": [("the horn's lower note, 0 to 2.6 s", 0.0, 2.6, 175.8), ("the horn's upper note, 0 to 2.6 s", 0.0, 2.6, 212.5),
                      ("the siren, 2.7 to 10 s", 2.7, 10.0, None)]}


def place(key):
    from strongest_tone_over_time import HOP, WIN, ridge
    lr, H, S = heard(key)                              # S: the page's readings, the Pitch read over 20 ms
    steps = lr.shape[1] // SPS
    old = {s["_source"]: np.zeros(steps) for s in S}
    for s in S:
        for r in s["stretches"]:
            s0 = int(round(r["time"] / A.STEP))
            old[s["_source"]][s0:s0 + int(round(r["_len"] / A.STEP))] = r["channels"].get("pitch") or 0.0
    new, on = {}, {}
    for k, src in enumerate(H.sources):
        new[k], on[k] = np.zeros(steps), np.zeros(steps, bool)
        new[k][src["start"]:src["stop"]] = read_pitch(H, src)[0]
        on[k][src["start"]:src["stop"]] = src["own"][:, src["start"]:src["stop"]].any(0)
    n = sum(v.sum() for v in on.values())
    share = lambda f: 100 * sum((f[k][on[k]] > 0).sum() for k in f) / n
    out = ["\n%s: %d sources, %d steps of 5 ms in which a source sounds; a Pitch in %.0f%% of them on the page, %.0f%% with the new reading"
           % (key, len(H.sources), n, share(old), share(new))]
    tone = ridge(lr.mean(0), 500.0, 4000.0)            # the strongest tone of the recording itself, every 5 ms
    for label, t0, t1, hz in WINDOWS.get(key, []):
        a, b = int((t0 + LEAD) / A.STEP), int((t1 + LEAD) / A.STEP)
        if hz is None:                                 # against the strongest tone, where it stands 15 dB above the rest
            want = np.zeros(steps)
            i = np.round((tone[:, 0] * FS - SPS // 2) / SPS).astype(int)
            ok = (i >= 0) & (i < steps) & (tone[:, 2] >= 15)
            want[i[ok]] = tone[ok, 1]
        else:
            want = np.full(steps, hz)
        for name, f in (("page", old), ("new", new)):
            m = sum(on[k][a:b].sum() for k in f)
            fits = sum(((np.abs(f[k][a:b] / np.maximum(want[a:b], 1) - 1) <= 0.03) & on[k][a:b]).sum() for k in f)
            got = np.concatenate([f[k][a:b][on[k][a:b] & (f[k][a:b] > 0)] for k in f])
            out.append("  %-34s %-5s source steps %4d, with a Pitch %3.0f%%, within 3%% of %s %3.0f%%; the Pitches read: middle %s Hz, from %s to %s"
                       % (label, name, m, 100 * len(got) / max(m, 1), "the strongest tone" if hz is None else "%g Hz" % hz, 100 * fits / max(m, 1),
                          *(("%d" % v for v in np.percentile(got, [50, 10, 90])) if len(got) else ("-", "-", "-"))))
    return "\n".join(out)


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "known":
        known_report()
    elif mode == "voices":
        with Pool(2) as pool:
            for text in pool.map(voice, [("the woman's first sentence", ("slt", 1)), ("the man's third sentence", ("bdl", 3))]):
                print(text)
    elif mode == "places":
        with Pool(6) as pool:
            for text in pool.map(place, ["hallway", "street", "rain", "kitchen", "workshop", "birds"], chunksize=1):
                print(text)
    elif mode == "make":
        with Pool(len(Z.SOUNDS)) as pool:
            for text in pool.map(make, list(Z.SOUNDS), chunksize=1):
                print(text)
        with Pool(2) as pool:
            for text in pool.map(files_of_voice, ["woman-sentence-1", "man-sentence-3"]):
                print(text)
    elif mode == "voice-clips":
        with Pool(2) as pool:
            for text in pool.map(clips_of_voice, ["woman-sentence-1", "man-sentence-3"]):
                print(text)
