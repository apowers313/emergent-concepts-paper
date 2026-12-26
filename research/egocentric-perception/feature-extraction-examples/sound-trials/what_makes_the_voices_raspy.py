"""A check: what makes a voice generated from Features rough ("raspy") when the recording is not?

Three things can, and each is measured here without an ear: on the two voices, and on two made-up voices that
hold no noise at all and whose pitch is known, so that any noise or wobble found in their clips is an error.

  - Noise.  Each band of a reading with a Pitch is generated partly from a tone and partly from noise, by the share
    of the band that the extractors read as following the Pitch.  The same clip is generated twice with different
    noise; what differs between the two is the noise, so its share of the voiced sound can be measured exactly.
  - Gaps.  A voiced reading given no Pitch is generated wholly from noise.
  - Wobble.  The Pitch the generator is told, against the true pitch (or, for a recorded voice, the pitch followed
    closely on the recording): how far it strays from one 5 ms step to the next.

The clips are made as clip 9 of the comparison page is (sound-trials/pitch_over_its_own_periods.py).

What was found (modes measure, periods, share, ways):
  - An event holds a Feature's first value for as long as later readings stay within its tolerance.  The share
    of each band that follows the Pitch had a tolerance of 0.3, and the first reading at a voice's onset is low:
    a made-up voice with no noise came out 7% noise from its events and 0 to 2% from its readings.
  - generate() makes the share that does not follow the Pitch from steady noise, on top of a tone that already
    changes from period to period as a voice does: the man's low region is 0.93 alike from one period to the
    next in the recording, 0.94 made wholly from the tone, and 0.84 in clip 9.
  - The Pitch told jumps an octave for a single 5 ms step a few times a sentence (woman 7, man 3).
  - Not a cause: reading the share over two or three periods and not four changes it by 0.01.

Run from the page folder:
  python3 sound-trials/what_makes_the_voices_raspy.py measure
  python3 sound-trials/what_makes_the_voices_raspy.py periods    how alike one period is to the next in the recording and in the clips
  python3 sound-trials/what_makes_the_voices_raspy.py ways       ways of making the clip, each measured both ways
  python3 sound-trials/what_makes_the_voices_raspy.py share      the share that follows the Pitch read over four, three and two periods
  python3 sound-trials/what_makes_the_voices_raspy.py phones     the speech sounds of the two sentences and when each starts
  python3 sound-trials/what_makes_the_voices_raspy.py look <voice> <t0> <t1>     one stretch step by step: see look()
  python3 sound-trials/what_makes_the_voices_raspy.py clips      clips 10 and 10b of the comparison page for the two voices, then checks of the files
"""
import copy
import sys
from multiprocessing import Pool
from types import SimpleNamespace

import numpy as np
from scipy import signal

sys.path.insert(0, ".")
sys.path.insert(0, "sound-trials")
import pitch_over_its_own_periods as N

A, M, T, Z, FS, SPS, NB = N.A, N.M, N.T, N.Z, N.FS, N.SPS, N.A.N_BANDS
GROUPS = [("100 to 1,000 Hz", range(0, 10)), ("1,000 to 3,200 Hz", range(10, 15)), ("3,200 to 6,400 Hz", range(15, 18))]
VOICES = {"woman-sentence-1": "the woman's first sentence", "man-sentence-3": "the man's third sentence"}
MADE_UP = {"made-up low voice with no noise in it, 85 to 120 Hz": 100.0, "made-up high voice with no noise in it, 180 to 250 Hz": 210.0}
LEAD = int(0.2 * FS)
REGIONS = [("100 to 1,000 Hz", 100.0, 1000.0), ("1,000 to 3,200 Hz", 1000.0, 3200.0), ("3,200 to 6,400 Hz", 3200.0, 6400.0)]


def made_up_voice(mid):
    """(samples, pitch sample by sample): overtones of a sliding pitch shaped like a vowel, and nothing else."""
    t = np.arange(int(1.4 * FS)) / FS
    f0 = mid * 2 ** (0.2 * np.sin(2 * np.pi * 1.0 * t) + 0.05 * np.sin(2 * np.pi * 3.7 * t))
    phase = 2 * np.pi * np.cumsum(f0) / FS
    x = np.zeros(len(t))
    for k in range(1, int(6000 / f0.min()) + 1):
        f = k * f0
        shape = sum(1 / (1 + ((f - c) / w) ** 2) for c, w in ((600.0, 100.0), (1300.0, 120.0), (2600.0, 180.0), (3600.0, 250.0)))
        x += np.cos(k * phase) * (1 + 8 * shape) / k * (f < 6000)
    return M.ramp(0.1 * x / np.sqrt(np.mean(x ** 2)), 10), f0


def heard(name, **kw):
    """(recording, what the ear heard, readings with the new Pitch and the Tones, what generate() uses, the pitch
    to judge by at every 5 ms step).  Keywords go to the Pitch reading."""
    if name in VOICES:
        lr, H, S, lead, use = Z.sound(name)
        ref = N.close_pitch(lr.mean(0))
    else:
        x, f0 = made_up_voice(MADE_UP[name])
        M.TD_SPAN_US = Z.TD0
        lr = T.mics([(np.concatenate([np.zeros(LEAD), x, np.zeros(LEAD)]), 0.0, 1.5)])[0]
        H = A.hear(lr)
        S, use = A.follow(H), A.OWN_MOVES
        k = np.arange(lr.shape[1] // SPS) * SPS + SPS // 2 - LEAD - int(round(1.5 / M.SOUND_SPEED * FS))
        ref = np.where((k >= 0) & (k < len(f0)), f0[np.clip(k, 0, len(f0) - 1)], 0.0)
    return lr, H, N.with_new_pitch(H, Z.with_tones(H, S), **kw), use, ref[:lr.shape[1] // SPS]


def played(H, readings, steps):
    """The readings generate() is given: made from each source's events."""
    return [Z.rebuilt(N.events(s, H.sources[s["_source"]], False), steps) for s in readings]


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
    """The same readings with the tone-and-noise mix of every band set so that the generated sound, read again by
    the same extractor, has the share that follows the Pitch that the readings call for.  generate() already sets
    its levels this way.  A tone whose pitch and level move as a voice's do reads as following less than wholly
    with no noise in it, so noise added by the plain share is added on top of that.  Each source is first made
    wholly from the tone and read again: the share that then follows, band by band over the whole source, is
    what a band with no noise reads here, and the share called for is taken as a part of that."""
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
        own = np.zeros((len(A.BAND_OF), steps), bool)
        for r, (s0, s1) in zip(recs, span):
            own[np.isin(A.BAND_OF, [b for b, v in enumerate(r["channels"]["bands"]) if v is not None]), s0:s1] = True
        on = np.nonzero(own.any(0))[0]
        bands, P = M.listen(A.generate(all_tone([cur]), dur, use))
        src = {"own": own, "power": P * own[None], "start": int(on[0]), "stop": int(on[-1]) + 1}
        at = N.read_pitch(SimpleNamespace(bands=bands), src)[2]
        pw, num, den = P.mean(0), np.zeros(NB), np.zeros(NB)
        for r, (s0, s1) in zip(recs, span):
            if "pitch" in r["channels"] and s1 > s0:
                w = pw[:, s0:s1].mean(1)
                num, den = num + A.band_sum(at[:, s0 - src["start"]:s1 - src["start"]].mean(1) * w), den + A.band_sum(w)
        top = np.clip(num / (den + 1e-30), 0.05, 1.0)   # what a band made wholly from the tone reads
        for r in recs:
            ch = r["channels"]
            if "pitch" in ch:
                ch["follows"] = [None if v is None else float(np.clip(v / top[b], 0.0, 1.0)) for b, v in enumerate(ch["follows"])]
        out.append(cur)
    return out


def noise_share(found, dur, use, voiced):
    """Share of the voiced sound's power that is made from noise, in each group of bands and in all."""
    a, b = (A.generate(Z.split_tones(found, dur), dur, use, seed=k) for k in (0, 1))
    P, D = T.cell_power(a), T.cell_power(a - b) / 2
    n = min(P.shape[1], len(voiced))
    v = voiced[:n]
    rows = [np.isin(A.BAND_OF, list(g)) for _, g in GROUPS] + [np.ones(len(A.BAND_OF), bool)]
    return [float(D[r][:, :n][:, v].sum() / (P[r][:, :n][:, v].sum() + 1e-30)) for r in rows], a


def measure(name):
    lr, H, new, use, ref = heard(name)
    dur, steps = lr.shape[1] / FS, lr.shape[1] // SPS
    voiced = ref > 0
    found = played(H, new, steps)
    out = ["\n%s" % VOICES.get(name, name)]
    # what the extractors read: the share of each band that follows the Pitch, weighted by the band's power
    num, den, harm = np.zeros(NB), np.zeros(NB), []
    for s in new:
        for r in s["stretches"]:
            ch, s0 = r["channels"], int(round(r["time"] / A.STEP))
            if "pitch" in ch and voiced[s0:s0 + 4].all():
                harm.append(ch["harmonicity"])
                for b in range(NB):
                    if ch["bands"][b] is not None and ch["follows"][b] is not None:
                        p = 10 ** (ch["bands"][b] / 10)
                        num[b], den[b] = num[b] + p * ch["follows"][b], den[b] + p
    grp = lambda g: num[list(g)].sum() / max(den[list(g)].sum(), 1e-30)
    out.append("  read by the extractors in voiced readings: Harmonicity %.2f (middle); share that follows the Pitch %s; all %.2f"
               % (np.median(harm), "; ".join("%s %.2f" % (label, grp(g)) for label, g in GROUPS), num.sum() / den.sum()))
    shares, _ = noise_share(found, dur, use, voiced)
    out.append("  share of the clip's voiced sound made from noise: %s; all %.0f%%"
               % ("; ".join("%s %.0f%%" % (label, 100 * v) for (label, _), v in zip(GROUPS, shares)), 100 * shares[-1]))
    # gaps: voiced readings the generator is given without a Pitch
    n = gaps = 0
    for s in found:
        for r in s["stretches"]:
            s0 = int(round(r["time"] / A.STEP))
            if s0 + 4 <= steps and voiced[s0:s0 + 4].all():
                n, gaps = n + 1, gaps + ("pitch" not in r["channels"])
    told = N.told(found, steps)
    both = voiced & (told > 0)
    held = N.held_steps(H, steps)
    out.append("  voiced readings some source holds: %d, given no Pitch %d (%.0f%%); voiced steps no source holds at all: %d of %d"
               % (n, gaps, 100 * gaps / max(n, 1), int((voiced & ~held).sum()), int(voiced.sum())))
    # wobble: how far the Pitch told strays from the reference, beyond a steady offset over 25 ms
    d = np.zeros(steps)
    d[both] = 1200 * np.log2(told[both] / ref[both])
    wob = [d[i] - np.median(d[i - 2:i + 3]) for i in range(2, steps - 2) if both[i - 2:i + 3].all()]
    off = d[both]
    out.append("  the Pitch told against the %s: off by %.1f%% (middle), by more than 3%% in %.0f%% of steps; from step to step it strays %.2f%% (RMS)"
               % ("true pitch" if name in MADE_UP else "pitch followed closely on the recording", 100 * (2 ** (np.median(np.abs(off)) / 1200) - 1),
                  100 * (np.abs(off) > 1200 * np.log2(1.03)).mean(), 100 * (2 ** (np.sqrt(np.mean(np.square(wob))) / 1200) - 1)))
    return "\n".join(out)


def alike(x, ref):
    """How alike one period of a sound is to the next, in three frequency regions, with no use of the extractors:
    at every voiced 5 ms step the two periods before the step's middle are compared with the same sound one period
    later (the period within 8% of the reference, whichever fits best), and the results are averaged by power.
    1 is a sound that repeats exactly; noise gives about 0.2."""
    out = []
    for _, lo, hi in REGIONS:
        y = signal.sosfiltfilt(signal.butter(4, [lo, hi], "bandpass", fs=FS, output="sos"), x)
        num = den = 0.0
        for s in np.nonzero(ref > 0)[0]:
            c, T = s * SPS + SPS // 2, FS / ref[s]
            best = -1.0
            for L in range(int(0.92 * T), int(np.ceil(1.08 * T)) + 1):
                a0 = c - int(round(2 * T))
                if a0 < 0 or c + L > len(y):
                    continue
                u, v = y[a0:c], y[a0 + L:c + L]
                best = max(best, float(u @ v / (np.sqrt((u @ u) * (v @ v)) + 1e-30)))
            if best > -1.0:
                w = float((y[max(c - int(2 * T), 0):c] ** 2).sum())
                num, den = num + w * best, den + w
        out.append(num / max(den, 1e-30))
    return out


def periods(name):
    lr, H, new, use, ref = heard(name)
    dur, steps = lr.shape[1] / FS, lr.shape[1] // SPS
    found = played(H, new, steps)
    gen = lambda f: A.generate(Z.split_tones(f, dur), dur, use).mean(0)
    rows = [("the recording" if name in VOICES else "the made-up sound itself", lr.mean(0)),
            ("clip 9: generated from the events", gen(found)),
            ("the same with every voiced band made wholly from the tone", gen(all_tone(found)))]
    if name in VOICES:
        import extraction_or_generation as X
        lead = int(Z.sound(name)[3])
        rows[1:1] = [("clip 3: only what sources hold", np.concatenate([np.zeros(lead), X.clip(name, "3-only-what-sources-hold").mean(0)])),
                     ("clip 4b: tone or noise, pitch followed closely", np.concatenate([np.zeros(lead), X.clip(name, "4b-with-the-pitch-followed-closely").mean(0)]))]
    out = ["\n%s: how alike one period is to the next, by region (%s)" % (VOICES.get(name, name), "; ".join(r[0] for r in REGIONS))]
    for label, x in rows:
        out.append("  %-58s %s" % (label, "   ".join("%.2f" % v for v in alike(x, ref))))
    rng = np.random.default_rng(1)
    out.append("  %-58s %s" % ("noise alone, for scale", "   ".join("%.2f" % v for v in alike(rng.standard_normal(lr.shape[1]), ref))))
    # sudden jumps of the Pitch told, which no voice makes
    told = N.told(found, steps)
    for label, f in (("the Pitch told", told), ("the reference pitch", ref)):
        a, b = f[:-1], f[1:]
        both = (a > 0) & (b > 0)
        jump = np.abs(np.log2(b[both] / a[both]))
        out.append("  %-58s steps %d; jumps from one 5 ms step to the next of more than 5%%: %d, of more than 20%%: %d"
                   % (label, int(both.sum()), int((jump > np.log2(1.05)).sum()), int((jump > np.log2(1.2)).sum())))
    return "\n".join(out)


def follows_by_region(new, voiced):
    num, den = np.zeros(NB), np.zeros(NB)
    for s in new:
        for r in s["stretches"]:
            ch, s0 = r["channels"], int(round(r["time"] / A.STEP))
            if "pitch" in ch and voiced[s0:s0 + 4].all():
                for b in range(NB):
                    if ch["bands"][b] is not None and ch["follows"][b] is not None:
                        p = 10 ** (ch["bands"][b] / 10)
                        num[b], den[b] = num[b] + p * ch["follows"][b], den[b] + p
    return [num[list(g)].sum() / max(den[list(g)].sum(), 1e-30) for _, g in GROUPS]


def share_stretch(name):
    """The share of each band that follows the Pitch, read over four, three and two periods: what is read, how much
    noise the clip then holds, and how alike its periods are.  Made from the readings, with no events."""
    out = ["\n%s" % VOICES.get(name, name)]
    for per in (None, 3.0, 2.0):
        lr, H, new, use, ref = heard(name, share=per)
        dur, voiced = lr.shape[1] / FS, ref > 0
        if per is None:
            out.append("  %-34s %-22s | %-28s | %s" % ("", "share that follows", "noise in the voiced sound", "one period like the next"))
            out.append("  %-34s %-22s | %-28s | %s" % ("the recording" if name in VOICES else "the made-up sound itself", "", "", "   ".join("%.2f" % v for v in alike(lr.mean(0), ref))))
        found = [{"stretches": s["stretches"], "stop": s["stop"]} for s in new]
        shares, y = noise_share(found, dur, use, voiced)
        out.append("  %-34s %-22s | %-28s | %s" % ("read over %g periods" % (per or N.PERIODS), "  ".join("%.2f" % v for v in follows_by_region(new, voiced)),
                                                 "  ".join("%3.0f%%" % (100 * v) for v in shares), "   ".join("%.2f" % v for v in alike(y.mean(0), ref))))
    return "\n".join(out)


FOLLOWS_TOL = 0.09            # the share that follows is read in tenths: a change of one tenth is an event


def played_finer(H, readings, steps):
    """As played(), with the share of each band that follows the Pitch held to a tenth and not to three tenths."""
    was, A.TOL["follows"] = A.TOL["follows"], FOLLOWS_TOL
    try:
        return played(H, readings, steps), sum(sum(A.count_events(N.events(s, H.sources[s["_source"]], False)).values()) for s in readings)
    finally:
        A.TOL["follows"] = was


def jumps(found, steps):
    f = N.told(found, steps)
    a, b = f[:-1], f[1:]
    return int(((a > 0) & (b > 0) & (np.abs(np.log2(np.maximum(b, 1) / np.maximum(a, 1))) > np.log2(1.2))).sum())


def ways(name):
    """Ways of making the clip, each by how much of its voiced sound is noise and by how alike its periods are."""
    lr, H, new, use, ref = heard(name)
    dur, steps = lr.shape[1] / FS, lr.shape[1] // SPS
    voiced = ref > 0
    secs = dur - 0.4 * (name in MADE_UP)
    found = played(H, new, steps)
    was = sum(sum(A.count_events(N.events(s, H.sources[s["_source"]], False)).values()) for s in new)
    fine, count = played_finer(H, new, steps)
    steady = heard(name, lone=True)[2]
    best, count2 = played_finer(H, steady, steps)
    rows = [("clip 9: from the events", found), ("from the readings, no events", [{"stretches": s["stretches"], "stop": s["stop"]} for s in new]),
            ("1. events, the share that follows held to a tenth", fine), ("2. clip 9 with the mix checked by listening", checked_by_listening(found, dur, use)),
            ("1 and 2", checked_by_listening(fine, dur, use)), ("1, 2 and no Pitch of one lone step", checked_by_listening(best, dur, use)),
            ("every voiced band wholly from the tone", all_tone(found))]
    out = ["\n%s   (events a second: clip 9 %d, with 1 %d, with 1 and no lone step %d)" % (VOICES.get(name, name), was / secs, count / secs, count2 / secs),
           "  %-52s noise in voiced sound: three regions, all  | one period like the next | jumps of the Pitch over 20%% in one step" % "",
           "  %-52s %26s | %s" % ("the recording" if name in VOICES else "the made-up sound itself", "", "   ".join("%.2f" % v for v in alike(lr.mean(0), ref)))]
    for label, f in rows:
        shares, y = noise_share(f, dur, use, voiced)
        out.append("  %-52s %s | %s | %d" % (label, "  ".join("%4.0f%%" % (100 * v) for v in shares), "   ".join("%.2f" % v for v in alike(y.mean(0), ref)), jumps(f, steps)))
    return "\n".join(out)


def look(name, t0, t1):
    """One stretch of a voice, 5 ms step by step: the speech sound, the pitch followed closely on the recording,
    the Pitch read and how much of the sound repeats, the Pitch the generator is told in clip 10, whether a source
    holds the step, the level of the recording and of clip 10 as the ear hears them, and the share of clip 10's
    sound in that step that is noise."""
    key = dict(Z.SOUNDS)[name][1]
    phones = T.sentence(*key)[1]
    lr, H, new, use, ref = heard(name, lone=True)
    dur, steps = lr.shape[1] / FS, lr.shape[1] // SPS
    fixed = checked_by_listening(played_finer(H, new, steps)[0], dur, use)
    a, b = (A.generate(Z.split_tones(fixed, dur), dur, use, seed=k) for k in (0, 1))
    P0, P1, D = T.cell_power(lr), T.cell_power(a), T.cell_power(a - b) / 2
    told, held = N.told(fixed, steps), N.held_steps(H, steps)
    read, strength, who = np.zeros(steps), np.zeros(steps), np.full(steps, -1)
    top = np.zeros(steps)
    for k, src in enumerate(H.sources):
        p, st, _ = N.read_pitch(H, src, lone=True)
        lev = src["power"].mean(0).sum(0)[src["start"]:src["stop"]]
        on = lev > top[src["start"]:src["stop"]]
        sl = slice(src["start"], src["stop"])
        read[sl][on], strength[sl][on], who[sl][on], top[sl][on] = p[on], st[on], k, lev[on]
    print("%s, %.2f to %.2f s; sources: %s" % (VOICES[name], t0, t1, ", ".join("%d: %.2f-%.2f s" % (k, s["start"] * A.STEP, s["stop"] * A.STEP) for k, s in enumerate(H.sources))))
    print("   time  sound  closely   read  repeats   told  source  recording dB  clip 10 dB   noise")
    for s in range(int(t0 / A.STEP), int(t1 / A.STEP)):
        t = (s + 0.5) * A.STEP - 0.0044
        ph = next((q for x, y, q in phones if x <= t < y), "-")
        print("  %.3f  %-5s  %6.0f  %6.0f  %6.2f  %6.0f  %5s  %12.1f  %10.1f  %5.0f%%"
              % (s * A.STEP, ph, ref[s], read[s], strength[s], told[s], who[s] if held[s] else "none", 10 * np.log10(P0[:, s].sum() + 1e-12) + 93,
                 10 * np.log10(P1[:, s].sum() + 1e-12) + 93, 100 * D[:, s].sum() / (P1[:, s].sum() + 1e-30)))


CLIPS = ("10-as-9-with-less-noise-in-the-voiced-sound", "10b-a-test-as-10-with-no-noise-at-all-in-voiced-sound")


def clips(name):
    """Two clips of a voice for the comparison page.  The first is clip 9 with three faults fixed: the share that
    follows the Pitch held to a tenth, the tone-and-noise mix checked by listening, no Pitch of one lone step.
    The second is a test for the ear only: the same with every voiced band made wholly from the tone."""
    import extraction_or_generation as X
    lr, H, new, use, ref = heard(name, lone=True)
    dur, steps = lr.shape[1] / FS, lr.shape[1] // SPS
    fixed = checked_by_listening(played_finer(H, new, steps)[0], dur, use)
    one = T.read_wav("%s/trial-steps-%s-1-recorded.wav" % (M.SND, name))[0]
    scale = np.abs(one).max() / np.abs(lr).max() / 0.9          # the gain the other clips of this sound were given (write_wav adds its own 0.9)
    tops = []
    for label, f in zip(CLIPS, (fixed, all_tone(fixed))):
        y = A.generate(Z.split_tones(f, dur), dur, use) * scale
        tops.append(float(np.abs(y).max()))
        M.write_wav("trial-steps-%s-%s.wav" % (name, label), y / max(1.0, tops[-1]))
    careful = N.close_pitch(X.clip(name, "1-recorded").mean(0))
    rows = [X.row(label, X.clip(name, label), careful) for label in ("1-recorded", N.LABEL) + CLIPS]
    like = ["  %-58s %s" % (label, "   ".join("%.2f" % v for v in alike(X.clip(name, label).mean(0), careful))) for label in ("1-recorded", N.LABEL) + CLIPS]
    return "\n".join(["\n%s: the files on disk (tops %s)" % (VOICES[name], ", ".join("%.2f" % t for t in tops)), X.HEAD] + rows
                     + ["  one period like the next, in the three regions:"] + like)


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "measure":
        jobs = list(MADE_UP) + list(VOICES)
        with Pool(len(jobs)) as pool:
            for text in pool.map(measure, jobs, chunksize=1):
                print(text)
    elif mode == "ways":
        jobs = list(MADE_UP) + list(VOICES)
        with Pool(len(jobs)) as pool:
            for text in pool.map(ways, jobs, chunksize=1):
                print(text)
    elif mode == "look":
        look(sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    elif mode == "phones":
        for name in VOICES:
            print(VOICES[name] + ": " + "  ".join("%s@%.2f" % (q, x) for x, _, q in T.sentence(*dict(Z.SOUNDS)[name][1])[1]))
    elif mode == "clips":
        with Pool(2) as pool:
            for text in pool.map(clips, list(VOICES), chunksize=1):
                print(text)
    elif mode == "share":
        jobs = list(MADE_UP) + list(VOICES)
        with Pool(len(jobs)) as pool:
            for text in pool.map(share_stretch, jobs, chunksize=1):
                print(text)
    elif mode == "periods":
        jobs = list(MADE_UP) + list(VOICES)
        with Pool(len(jobs)) as pool:
            for text in pool.map(periods, jobs, chunksize=1):
                print(text)
