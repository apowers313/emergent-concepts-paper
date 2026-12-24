"""Tests of the audio extractors on real sound: field recordings, speech, and several talkers at once.
The extractors are the ones in make_audio_examples.py, unchanged and with the same settings.

Run:  python3 make_audio_tests.py            (all three tests)
      python3 make_audio_tests.py real       (or: speech, talkers)
      python3 make_audio_tests.py prepare <folder with manifest.json and wav/>   (once, to bring in recordings)

Reads snd/real-*.wav with real-recordings.json (two-microphone field recordings and who made them) and
speech/<voice>/ (CMU ARCTIC sentences with phone labels).  Writes img/test-*.png, snd/test-*.wav and
audio-tests.json, which add_audio_sections.py turns into the page.  Needs numpy, scipy, PIL only."""
import glob
import itertools
import json
import os
import sys
import wave
from multiprocessing import Pool

import numpy as np
from PIL import Image
from scipy import signal

import make_audio_examples as M

HERE = M.HERE
FS = M.FS
OUT_JSON = os.path.join(HERE, "audio-tests.json")
REAL_SECONDS = 10.0
VOWELS = "aa ae ah ao aw ax ay eh er ey ih iy ow oy uh uw".split()
KINDS = {"vowel": VOWELS, "nasal": "m n ng".split(), "voiceless hiss": "s sh f th hh ch".split(), "voiced hiss": "z zh v dh jh".split(),
         "stop": "p t k b d g".split(), "glide": "l r w y".split()}
KIND_OF = {p: k for k, ps in KINDS.items() for p in ps}


# ---------- reading and writing ----------
def read_wav(path):
    with wave.open(path) as f:
        assert f.getsampwidth() == 2, path
        x = np.frombuffer(f.readframes(f.getnframes()), "<i2").astype(float) / 32768
        return x.reshape(-1, f.getnchannels()).T, f.getframerate()


def sentence(voice, n):
    """One recorded sentence at a fixed strength, with its phones as (start s, end s, name)."""
    base = os.path.join(HERE, "speech", voice, "arctic_a%04d" % n)
    x, fs = read_wav(base + ".wav")
    assert fs == FS
    x = x[0] / np.sqrt(np.mean(x[0] ** 2)) * 0.1
    phones, start = [], 0.0
    for line in open(base + ".lab"):
        p = line.split()
        if len(p) == 3 and p[0][0].isdigit():
            phones.append((start, float(p[0]), p[2]))
            start = float(p[0])
    return x, phones


def mics(parts, seconds=None, seed=42):
    """parts: (signal, direction in degrees, distance in m).  The two-microphone recording of them together,
    and of each alone, with the same faint microphone noise as the example scene."""
    n = min(len(x) for x, _, _ in parts) if seconds is None else int(seconds * FS)
    n -= n % int(M.TICK * FS)
    alone = [M.hear(x[:n], d, r) for x, d, r in parts]
    return sum(alone) + 0.001 * np.random.default_rng(seed).standard_normal((2, n)), alone


def cell_power(lr):
    return M.listen(lr)[1].mean(0)


def paint(E, cells, name, title, marks=(), w=900, h=280):
    """The ear's picture in gray with groups of cells in color.  cells: list of (mask, color).
    marks: (time s, label) drawn as thin lines with the label above the picture."""
    g = np.clip((E - 20) / 60, 0, 1)[..., None] * np.array([150.0, 150, 150]) + 40
    for mask, color in cells:
        g[mask] = 0.35 * g[mask] + 0.65 * np.array(color)
    dur = E.shape[1] * M.STEP_MS / 1000
    im, d, box = M.canvas(w, h, title)
    l, t, r, b = box
    t += 14
    box = (l, t, r, b)
    pic = Image.fromarray(g[::-1].astype(np.uint8)).resize((r - l - 1, b - t - 1), Image.NEAREST)
    im.paste(pic, (l + 1, t + 1))
    for x0, label in marks:
        x = l + x0 / dur * (r - l)
        d.line([x, t, x, b], fill=(255, 255, 255))
        d.text((x + 2, t - 13), label, fill="black", font=M.SMALL)
    M.axes(d, box, "time, s", "frequency, Hz", M.time_ticks(dur, 0.5 if dur <= 5 else 1.0), M.freq_ticks())
    im.save(os.path.join(M.OUT, name))


PAL = [(60, 120, 230), (240, 150, 40), (40, 170, 90), (220, 60, 60), (160, 90, 200), (0, 170, 180), (230, 200, 40), (240, 110, 170)]


def by_unit(recs):
    """Per unit: its records in tick order."""
    out = {}
    for k, tick, m in recs:
        out.setdefault(k, []).append((tick, m))
    return out


def unit_value(rows, name, where="channels"):
    """One value for a whole unit from its per-tick records: the median, weighted by power."""
    vals = [(m[where].get(name) if where else m.get(name), 10 ** (m["channels"]["level"] / 10)) for _, m in rows]
    vals = sorted((v, w) for v, w in vals if v is not None)
    if not vals:
        return None
    half = sum(w for _, w in vals) / 2
    acc = 0.0
    for v, w in vals:
        acc += w
        if acc >= half:
            return v


# ---------- 1. field recordings ----------
def already_on(lr, run=1.0):
    """A recording as heard by an ear that was switched on before it began.  Its first second is played
    backward in front of it, so that the filters and the recent-range test have settled, and nothing may
    start during that run-in: sound that is already going on when the recording begins has no start."""
    n = int(run * FS)
    k = n // M.SPS
    bands, P = M.listen(np.concatenate([lr[:, :n][:, ::-1], lr], 1))
    H = M.Heard.__new__(M.Heard)
    H.lr, H.bands, H.P = lr, bands[..., n:], P[..., k:]
    H.E = M.picture(H.P)
    H.units = [dict(u, mask=u["mask"][:, k:], old=u["old"][:, k:], clear=u["clear"][:, k:], start=u["start"] - k)
               for u in M.units(M.picture(P), skip=k)]
    for prev, u in zip(H.units, H.units[1:]):
        u["since_last"] = (u["start"] - prev["start"]) * M.STEP_MS / 1000
    return H


def prepare(src):
    """Bring field recordings in: 10 s of each at 16,000 samples a second, the loudest-changing stretch."""
    man = json.load(open(os.path.join(src, "manifest.json")))
    keep = []
    for rec in man:
        x, fs = read_wav(os.path.join(src, "wav", rec["name"]))
        g = np.gcd(FS, fs)
        y = signal.resample_poly(x, FS // g, fs // g, axis=1)
        n = int(REAL_SECONDS * FS)
        if y.shape[1] > n:                        # the 10 s with the most rises in level
            env = np.abs(y).mean(0)
            lev = 20 * np.log10(np.convolve(env, np.ones(800) / 800, "same") + 1e-6)[::800]
            rises = np.maximum(np.diff(lev), 0)
            score = np.convolve(rises, np.ones(int(REAL_SECONDS * 20)), "valid")
            a = int(np.argmax(score)) * 800
            y = y[:, a:a + n]
            rec["excerpt_start_s"] = round(rec.get("excerpt_start_s", 0) + a / FS, 1)
        rec["excerpt_duration_s"] = round(y.shape[1] / FS, 1)
        name = "real-" + rec["name"]
        y = y / np.max(np.abs(y)) * 0.9
        with wave.open(os.path.join(M.SND, name), "wb") as f:
            f.setnchannels(2)
            f.setsampwidth(2)
            f.setframerate(FS)
            f.writeframes((y.T * 32767).astype("<i2").tobytes())
        rec["file"] = name
        keep.append(rec)
        print(name, y.shape, rec["scene"])
    json.dump(keep, open(os.path.join(HERE, "real-recordings.json"), "w"), indent=1)


def without_range_test(fn):
    """Run fn with the start rule's recent-range test switched off, then switch it back on."""
    old, M.RANGE_K = M.RANGE_K, 0.0
    try:
        return fn()
    finally:
        M.RANGE_K = old


def noise():
    """False starts: how often the start rule fires on steady noise that has no events in it."""
    out = {}
    for name, same in (("different at the two microphones", False), ("the same at both microphones", True)):
        x = np.random.default_rng(1).standard_normal((2, 20 * FS))
        lr = np.stack([x[0], x[0]]) if same else x
        lr = lr * 10 ** ((70.0 - np.percentile(M.picture(M.listen(lr)[1]), 95)) / 20)
        out[name] = {"with_the_recent_range_test": round(len(already_on(lr).units) / 20, 2),
                     "without_it": round(len(without_range_test(lambda: already_on(lr)).units) / 20, 2)}
    return out


def one_real(rec):
    name = rec["file"][5:-4]
    lr, fs = read_wav(os.path.join(M.SND, rec["file"]))
    E0 = M.picture(M.listen(lr)[1])
    gain = 70.0 - np.percentile(E0, 95)          # a microphone gain: the loudest twentieth of the picture at 70 dB
    lr = lr * 10 ** (gain / 20)
    M.TD_SPAN_US = 800.0                         # spacing of these microphones is unknown, so look further
    H = already_on(lr)
    recs = M.emitted(H)
    rows = by_unit(recs)
    P = H.P.mean(0)
    claimed = np.zeros(P.shape, bool)
    for u in H.units:
        claimed |= u["mask"]
    audible = H.E > M.FLOOR_DB
    lasted = [(np.nonzero(u["mask"].any(0))[0][-1] - u["start"] + 1) * M.STEP_MS / 1000 for u in H.units]
    strength = [float(M.new_power(P, u, u["clear"]).sum()) for u in H.units]
    top = sorted(np.argsort(strength)[::-1][:3])
    td = [m["channels"]["time_difference"] for _, _, m in recs]
    stats = {
        "units": len(H.units), "units_per_second": round(len(H.units) / (lr.shape[1] / FS), 1),
        "share_of_power_in_units": round(float(P[claimed].sum() / P.sum()), 2),
        "share_of_audible_cells_in_units": round(float((claimed & audible).sum() / max(audible.sum(), 1)), 2),
        "median_unit_seconds": round(float(np.median(lasted)), 2) if lasted else None,
        "longest_unit_seconds": round(float(max(lasted)), 2) if lasted else None,
        "records": len(recs),
        "share_of_records_with_pitch": round(float(np.mean(["pitch" in m["channels"] for _, _, m in recs])), 2) if recs else None,
        "median_agreement": round(float(np.median([m["agreement"] for _, _, m in recs])), 2) if recs else None,
        "time_difference_quartiles": [round(float(v)) for v in np.percentile(td, [25, 50, 75])] if td else None,
        "gain_db": round(float(gain), 1),
        "units_per_second_without_the_recent_range_test": round(len(without_range_test(lambda: already_on(lr)).units) / (lr.shape[1] / FS), 1),
    }
    paint(H.E, [], f"test-real-{name}-ear.png", "The ear's picture")
    paint(H.E, [(u["mask"], PAL[k % len(PAL)]) for k, u in enumerate(H.units)], f"test-real-{name}-units.png",
          f"The {len(H.units)} units found: each color is one unit, gray belongs to none")
    M.write_wav(f"test-real-{name}.wav", lr)
    M.write_wav(f"test-real-{name}-rebuilt.wav", M.rebuild(recs, lr.shape[1] / FS))
    share = sum(M.unit_share(H, k) for k in range(len(H.units))) if H.units else np.zeros(P.shape)
    share = np.clip(share, 0, 1)
    M.write_wav(f"test-real-{name}-in-units.wav", M.cut_out(H, share))
    M.write_wav(f"test-real-{name}-left-over.wav", M.cut_out(H, 1 - share))
    cuts = []
    for j, k in enumerate(top):
        M.write_wav(f"test-real-{name}-unit-{j + 1}.wav", M.cut_out(H, M.unit_share(H, k)))
        u = H.units[k]
        tick, best = max(rows[k], key=lambda r: r[1]["channels"]["level"]) if k in rows else (None, None)
        cuts.append({"file": f"test-real-{name}-unit-{j + 1}.wav", "start_s": round(u["start"] * M.STEP_MS / 1000, 2),
                     "seconds": round(float(lasted[k]), 2),
                     "record": None if best is None else M.cand(best, tick, list(best["channels"]))})
    for c in cuts:                                # the spacing of these microphones is not known, so no angle
        if c["record"]:
            c["record"]["locus"].pop("direction")
    return {"name": name, "scene": rec["scene"], "title": rec["title"], "author": rec["author"], "license": rec["license"],
            "page_url": rec["page_url"], "what_is_audible": rec.get("what_is_audible", ""), "recording_setup": rec.get("recording_setup", ""),
            "lossy_preview": rec.get("lossy_preview", False), "stats": stats, "cuts": cuts}


def real():
    man = json.load(open(os.path.join(HERE, "real-recordings.json")))
    with Pool(min(len(man), 10)) as pool:
        return pool.map(one_real, man)


# ---------- 2. speech ----------
def from_channel_levels(H, step_ms, seed=0):
    """Noise that carries nothing but the level in each of the 40 channels, read once every `step_ms`."""
    k = int(round(step_ms / M.STEP_MS))
    steps = H.P.shape[-1] // k * k
    coarse = H.P[..., :steps].reshape(2, M.N_CH, -1, k).mean(-1)
    n = steps * M.SPS
    at = (np.arange(coarse.shape[-1]) + 0.5) * k * M.SPS
    rng = np.random.default_rng(seed)
    y = np.zeros((2, n))
    for c, (b, a) in enumerate(M._BANK):
        carrier = signal.lfilter(b, a, rng.standard_normal(n))
        carrier /= np.sqrt(np.mean(carrier ** 2))
        for side in (0, 1):
            amp = np.interp(np.arange(n), at, np.sqrt(coarse[side, c]))
            y[side] += signal.lfilter(b, a, (carrier * amp)[::-1])[::-1]
    return y * np.sqrt(np.mean(H.lr[:, :n] ** 2) / np.mean(y ** 2))


def with_tick(seconds, fn):
    """Run fn with a different tick length, then put the page's tick back."""
    old = M.TICK, M.STEPS_PER_TICK
    M.TICK, M.STEPS_PER_TICK = seconds, int(round(seconds * 1000 / M.STEP_MS))
    try:
        return fn()
    finally:
        M.TICK, M.STEPS_PER_TICK = old


def two_peaks(w):
    """The two channels that stand out most from their neighbors, low one first (log2 Hz)."""
    sh = M.sharpened(w)
    tops = [c for c in range(1, M.N_CH - 1) if sh[c] >= sh[c - 1] and sh[c] >= sh[c + 1]]
    tops = sorted(sorted(tops, key=lambda c: -sh[c])[:2])
    while len(tops) < 2:
        tops.append(tops[-1] if tops else 0)
    return [float(np.log2(M.CF[c])) for c in tops]


def one_sentence(job):
    voice, n = job
    x, phones = sentence(voice, n)
    lr, _ = mics([(x, 0.0, 1.5)])
    H = M.Heard(lr)
    lag = 1.5 / M.SOUND_SPEED
    spoken = [(a + lag, b + lag, p) for a, b, p in phones if p != "pau"]
    t0, t1 = spoken[0][0], spoken[-1][1]
    starts = np.array([u["start"] * M.STEP_MS / 1000 for u in H.units])
    stops = np.array([(np.nonzero(u["mask"].any(0))[0][-1] + 1) * M.STEP_MS / 1000 for u in H.units])
    edges = np.concatenate([starts, stops])
    inner = [b for (a, b, p), (a2, b2, p2) in zip(spoken, spoken[1:]) if abs(b - a2) < 1e-6]      # boundaries between two phones
    rng = np.random.default_rng(n)
    rand = rng.uniform(t0, t1, len(inner))
    near = lambda ts: float(np.mean([np.min(np.abs(edges - t)) <= 0.02 for t in ts])) if len(edges) and len(ts) else 0.0
    mids = [(a + b) / 2 for a, b, p in spoken if p in VOWELS]
    per_syll = [int(((starts >= m0) & (starts < m1)).sum()) for m0, m1 in zip([t0 - 0.05] + mids[:-1], mids)]
    tokens = []
    P = H.P.mean(0)
    for a, b, p in spoken:
        if p not in VOWELS or b - a < 0.05:
            continue
        s0, s1, sm = int(a * 200), int(b * 200), int((a + b) * 100)
        w = P[:, s0:s1].mean(1)
        prof = M.db(w)
        tok = {"vowel": p, "sentence": n, "profile": (prof - prof.mean()).tolist(), "peaks": two_peaks(w), "emitted": None,
               "bands8": (prof - prof.mean()).reshape(8, 5).mean(1).tolist()}
        owners = [u for u in H.units if u["clear"][:, max(sm - 2, 0):sm + 3].any()]
        if owners:
            u = max(owners, key=lambda u: u["clear"][:, max(sm - 2, 0):sm + 3].sum())
            m = M.measure(H.bands, H.P, u, sm // M.STEPS_PER_TICK)
            if m:
                c = m["channels"]
                tok["emitted"] = [float(np.log2(c["center"])), c["spread"], float(np.log2(c.get("peak", c["center"])))]
        tokens.append(tok)
    kinds = []                                    # every speech sound of 40 ms or more: its kind, and what is emitted at its middle
    for a, b, p in spoken:
        if p not in KIND_OF or b - a < 0.04:
            continue
        s0, s1, sm = int(a * 200), int(b * 200), int((a + b) * 100)
        prof = M.db(P[:, s0:s1].mean(1))
        tok = {"vowel": KIND_OF[p], "sentence": n, "profile": (prof - prof.mean()).tolist(), "emitted": None}
        owners = [u for u in H.units if u["clear"][:, max(sm - 2, 0):sm + 3].any()]
        if owners:
            u = max(owners, key=lambda u: u["clear"][:, max(sm - 2, 0):sm + 3].sum())
            m = M.measure(H.bands, H.P, u, sm // M.STEPS_PER_TICK)
            if m:
                c = m["channels"]
                tok["emitted"] = [c["level"], float(np.log2(c["center"])), c["spread"], c["harmonicity"], float("pitch" in c)]
        kinds.append(tok)
    return {"voice": voice, "kinds": kinds, "seconds": t1 - t0, "phones": len(spoken), "vowels": len(mids), "units": int(((starts >= t0 - 0.05) & (starts < t1)).sum()),
            "phone_seconds": [b - a for a, b, p in spoken], "boundaries": len(inner), "boundary_hit": near(inner), "random_hit": near(rand),
            "syllables_with_a_start": float(np.mean([k >= 1 for k in per_syll])), "starts_per_syllable": float(np.mean(per_syll)), "tokens": tokens}


def tell_apart(tokens, key):
    """Do these numbers differ between kinds of speech sound?  Each spoken sound is given the name of the kind
    whose average, taken over the other sentences, it is nearest to.  `right` is the share named correctly,
    worked out for each kind and then averaged over the kinds, so that a common kind counts no more than a
    rare one; picking blindly gives 1 in the number of kinds.  Only kinds spoken at least 15 times."""
    toks = [t for t in tokens if t[key] is not None]
    names = sorted({t["vowel"] for t in toks})
    names = [v for v in names if sum(t["vowel"] == v for t in toks) >= 15]
    toks = [t for t in toks if t["vowel"] in names]
    X = np.array([t[key] for t in toks], float)
    y = np.array([names.index(t["vowel"]) for t in toks])
    sent = np.array([t["sentence"] for t in toks])
    guess = np.zeros(len(y), int)
    for s in np.unique(sent):
        tr, te = sent != s, sent == s
        mu, sd = X[tr].mean(0), X[tr].std(0) + 1e-9
        Z = (X - mu) / sd
        means = np.stack([Z[tr & (y == k)].mean(0) for k in range(len(names))])
        guess[te] = np.argmin(((Z[te][:, None, :] - means[None]) ** 2).sum(-1), 1)
    return {"tokens": len(toks), "vowels": len(names), "right": round(float(np.mean([(guess[y == k] == k).mean() for k in range(len(names))])), 2),
            "by_picking_blindly": round(1 / len(names), 2), "right_counting_every_token": round(float((guess == y).mean()), 2),
            "by_guessing_the_commonest": round(float(np.bincount(y).max() / len(y)), 2)}


def speech():
    out = {}
    # one sentence to look at and listen to
    x, phones = sentence("slt", 1)
    lr, _ = mics([(x, 0.0, 1.5)])
    H = M.Heard(lr)
    lag = 1.5 / M.SOUND_SPEED
    paint(H.E, [(u["mask"], PAL[k % len(PAL)]) for k, u in enumerate(H.units)], "test-speech-units.png",
          f"One sentence: the {len(H.units)} units found, with the labeled speech sounds marked above",
          marks=[(a + lag, p) for a, b, p in phones if p != "pau"])
    dur = lr.shape[1] / FS
    M.write_wav("test-speech.wav", lr)
    recs = M.emitted(H)
    M.write_wav("test-speech-rebuilt-tick-100.wav", M.rebuild(recs, dur))
    recs30 = with_tick(0.03, lambda: M.emitted(H))
    M.write_wav("test-speech-rebuilt-tick-30.wav", with_tick(0.03, lambda: M.rebuild(recs30, dur)))
    M.write_wav("test-speech-levels-100.wav", from_channel_levels(H, 100))
    M.write_wav("test-speech-levels-30.wav", from_channel_levels(H, 30))
    M.write_wav("test-speech-levels-10.wav", from_channel_levels(H, 10))
    out["sentence"] = {"text": "Author of the danger trail, Philip Steels, etc.", "voice": "slt", "units": len(H.units), "seconds": round(dur, 2),
                       "records_tick_100": len(recs), "records_tick_30": len(recs30),
                       "sample": (lambda r: M.cand(r[2], r[1], list(r[2]["channels"])))(max(recs, key=lambda r: r[2]["channels"]["level"]))}
    # counts over 40 sentences from each of two voices
    with Pool(12) as pool:
        rows = pool.map(one_sentence, [(v, n) for v in ("slt", "bdl") for n in range(1, 41)])
    for voice in ("slt", "bdl"):
        rs = [r for r in rows if r["voice"] == voice]
        secs = sum(r["seconds"] for r in rs)
        ps = np.concatenate([r["phone_seconds"] for r in rs])
        toks = [t for r in rs for t in r["tokens"]]
        out[voice] = {
            "sentences": len(rs), "seconds_of_speech": round(secs, 1),
            "phones_per_second": round(sum(r["phones"] for r in rs) / secs, 1),
            "syllables_per_second": round(sum(r["vowels"] for r in rs) / secs, 1),
            "units_per_second": round(sum(r["units"] for r in rs) / secs, 1),
            "median_phone_ms": round(float(np.median(ps)) * 1000), "share_of_phones_shorter_than_100_ms": round(float(np.mean(ps < 0.1)), 2),
            "share_of_phones_shorter_than_30_ms": round(float(np.mean(ps < 0.03)), 2),
            "syllables_with_a_unit_start": round(float(np.mean([r["syllables_with_a_start"] for r in rs])), 2),
            "unit_starts_per_syllable": round(float(np.mean([r["starts_per_syllable"] for r in rs])), 2),
            "phone_boundaries_with_a_start_or_stop_within_20_ms": round(float(np.average([r["boundary_hit"] for r in rs], weights=[r["boundaries"] for r in rs])), 2),
            "random_moments_with_a_start_or_stop_within_20_ms": round(float(np.average([r["random_hit"] for r in rs], weights=[r["boundaries"] for r in rs])), 2),
            "vowel_tokens": len(toks), "vowel_tokens_inside_a_unit": round(float(np.mean([t["emitted"] is not None for t in toks])), 2),
            "kind_of_sound_from_emitted": tell_apart([t for r in rs for t in r["kinds"]], "emitted"),
            "kind_of_sound_from_40_channel_levels": tell_apart([t for r in rs for t in r["kinds"]], "profile"),
            "kind_tokens_inside_a_unit": round(float(np.mean([t["emitted"] is not None for r in rs for t in r["kinds"]])), 2),
            "vowels_from_center_spread_peak": tell_apart(toks, "emitted"),
            "vowels_from_two_peaks": tell_apart(toks, "peaks"),
            "vowels_from_8_band_levels": tell_apart(toks, "bands8"),
            "vowels_from_40_channel_levels": tell_apart(toks, "profile"),
        }
    return out


# ---------- 3. several talkers at once ----------
CASES = [
    ("woman left, man right", [("slt", -40.0), ("bdl", 30.0)]),
    ("woman and man, same place", [("slt", 0.0), ("bdl", 0.0)]),
    ("two women, left and right", [("slt", -40.0), ("clb", 30.0)]),
    ("two women, same place", [("slt", 0.0), ("clb", 0.0)]),
    ("three talkers apart", [("slt", -50.0), ("bdl", 0.0), ("clb", 50.0)]),
    ("four talkers apart", [("slt", -60.0), ("bdl", -20.0), ("clb", 20.0), ("rms", 60.0)]),
]
MIXES = 20


def k_means(v, k):
    """Split values on a line into k groups; returns a group number for each."""
    v = np.asarray(v, float)
    cen = np.quantile(v, (np.arange(k) + 0.5) / k)
    for _ in range(30):
        lab = np.argmin(np.abs(v[:, None] - cen[None]), 1)
        cen = np.array([v[lab == j].mean() if (lab == j).any() else cen[j] for j in range(k)])
    return lab


def best_naming(lab, e, k):
    """Which group is which talker: the naming that puts most power with its own talker.  e: (units, talkers)."""
    best = max(itertools.permutations(range(k)), key=lambda p: sum(e[u, p[lab[u]]] for u in range(len(lab))))
    return np.array([best[j] for j in lab])


def channel_groups(H, k):
    """Sort the picture channel by channel instead of unit by unit: in every tick each sounding channel's
    own time difference decides its group.  Returns (group per channel and tick, -1 where silent)."""
    P = H.P.mean(0)
    spt = M.STEPS_PER_TICK
    ticks = P.shape[1] // spt
    td = np.full((M.N_CH, ticks), np.nan)
    for tick in range(ticks):
        w = P[:, tick * spt:(tick + 1) * spt].mean(1)
        w = np.where(M.db(w) + 93.0 > M.FLOOR_DB, w, 0.0)
        if w.any():
            _, _, rows, shifts, _ = M.between_ears(H.bands, w, tick * spt * M.SPS, (tick + 1) * spt * M.SPS)
            td[w > 0, tick] = shifts[np.argmax(rows[w > 0], 1)]
    lab = np.full(td.shape, -1)
    ok = ~np.isnan(td)
    lab[ok] = k_means(td[ok], k)
    return lab


def channel_pitch_groups(H, k):
    """Sort the picture channel by channel by the repetition each channel follows: in every tick each sounding
    channel is compared with a delayed copy of itself, and the delay at which it agrees best (80 to 400 Hz)
    decides its group.  Returns (group per channel and tick, -1 where silent or not repeating)."""
    P = H.P.mean(0)
    spt = M.STEPS_PER_TICK
    ticks = P.shape[1] // spt
    pitch = np.full((M.N_CH, ticks), np.nan)
    for tick in range(ticks):
        w = P[:, tick * spt:(tick + 1) * spt].mean(1)
        w = np.where(M.db(w) + 93.0 > M.FLOOR_DB, w, 0.0)
        if w.any():
            _, _, _, rows, lags = M.periodicity(H.bands, w, tick * spt * M.SPS, (tick + 1) * spt * M.SPS)
            ok = (lags >= 1 / 400.0) & (lags <= 1 / 80.0)
            best = rows[:, ok].argmax(1)
            good = (w > 0) & (rows[:, ok].max(1) >= 0.3)
            pitch[good, tick] = np.log2(1 / lags[ok][best[good]])
    lab = np.full(pitch.shape, -1)
    ok = ~np.isnan(pitch)
    if ok.sum() >= k:
        lab[ok] = k_means(pitch[ok], k)
    return lab


def score_blocks(lab_c, Pk, total, k):
    """How well a channel-by-channel sorting keeps talkers apart."""
    spt = M.STEPS_PER_TICK
    blocks = Pk[:, :, :lab_c.shape[1] * spt].reshape(k, M.N_CH, -1, spt).sum(-1)       # (talkers, channels, ticks)
    eb = blocks[:, lab_c >= 0].T                                                        # (sorted blocks, talkers)
    named = best_naming(lab_c[lab_c >= 0], eb, k)
    mine = np.array([eb[named == t, t].sum() for t in range(k)])
    other = np.array([eb[named == t].sum() - eb[named == t, t].sum() for t in range(k)])
    return {"power_with_its_own_talker": float(mine.sum() / (eb.sum() + 1e-12)),
            "after_db": float(np.mean(10 * np.log10((mine + 1e-12) / (other + 1e-12)))),
            "kept": float(np.mean(mine / total)), "units_sorted": 1.0}, named


def sort_units(case, i, want_audio=False):
    """One mixture: units, what each is made of, and how well the emitted values sort them by talker."""
    label, who = CASES[case]
    k = len(who)
    parts = [(sentence(v, (i + 9 * j) % 40 + 1)[0], d, 1.5) for j, (v, d) in enumerate(who)]
    lr, alone = mics(parts, seed=100 + i)
    H = M.Heard(lr)
    Pk = np.stack([cell_power(a) for a in alone])                    # (talkers, channels, steps)
    total = Pk.sum((1, 2))
    rows = by_unit(M.emitted(H))
    ks = sorted(rows)
    e = np.array([[Pk[t][H.units[u]["clear"]].sum() for t in range(k)] for u in ks])       # power of each talker in each unit
    res = {"case": label, "units": len(H.units), "seconds": lr.shape[1] / FS,
           "in_units": float(e.sum() / total.sum()),
           "purity": float(e.max(1).sum() / e.sum()),
           "units_mostly_one_talker": float(np.mean(e.max(1) / (e.sum(1) + 1e-12) >= 0.8)),
           "before_db": float(np.mean([10 * np.log10(total[t] / (total.sum() - total[t])) for t in range(k)]))}
    own = Pk.argmax(0)                                               # which talker is strongest in each cell
    res["ideal_db"] = float(np.mean([10 * np.log10(Pk[t][own == t].sum() / (Pk.sum(0)[own == t].sum() - Pk[t][own == t].sum() + 1e-12)) for t in range(k)]))
    res["ideal_kept"] = float(np.mean([Pk[t][own == t].sum() / total[t] for t in range(k)]))

    def score(name, lab_units, labs):
        """lab_units: the unit numbers that got a group; labs: their talker."""
        idx = [ks.index(u) for u in lab_units]
        got = np.array([[e[idx[j], t] for t in range(k)] for j in range(len(idx))])
        mine = np.array([got[labs == t, t].sum() for t in range(k)])
        other = np.array([got[labs == t].sum() - got[labs == t, t].sum() for t in range(k)])
        res[name] = {"power_with_its_own_talker": float(mine.sum() / e.sum()),
                     "after_db": float(np.mean(10 * np.log10((mine + 1e-12) / (other + 1e-12)))),
                     "kept": float(np.mean(mine / total)),
                     "units_sorted": len(idx) / max(len(ks), 1)}

    direction = [unit_value(rows[u], "direction", None) for u in ks]
    lab_d = best_naming(k_means(direction, k), e, k)
    score("by_direction", ks, lab_d)
    pitched = [u for u in ks if unit_value(rows[u], "pitch") is not None]
    lab_p = None
    if k == 2 and len(pitched) >= 2:
        lab_p = best_naming(k_means(np.log2([unit_value(rows[u], "pitch") for u in pitched]), 2), e[[ks.index(u) for u in pitched]], 2)
        score("by_pitch", pitched, lab_p)
    lab_c = channel_groups(H, k)                                     # the same sorting without units
    spt = M.STEPS_PER_TICK
    blocks = Pk[:, :, :lab_c.shape[1] * spt].reshape(k, M.N_CH, -1, spt).sum(-1)       # (talkers, channels, ticks)
    eb = blocks[:, lab_c >= 0].T                                     # (sounding blocks, talkers)
    named = best_naming(lab_c[lab_c >= 0], eb, k)
    mine = np.array([eb[named == t, t].sum() for t in range(k)])
    other = np.array([eb[named == t].sum() - eb[named == t, t].sum() for t in range(k)])
    res["by_direction_per_channel"] = {"power_with_its_own_talker": float(mine.sum() / eb.sum()),
                                       "after_db": float(np.mean(10 * np.log10((mine + 1e-12) / (other + 1e-12)))),
                                       "kept": float(np.mean(mine / total)), "units_sorted": 1.0}
    if k == 2:
        lab_p2 = channel_pitch_groups(H, 2)
        res["by_pitch_per_channel"], named_p = score_blocks(lab_p2, Pk, total, 2)
    if want_audio:
        tag = "apart" if who[0][1] != who[1][1] else "together"
        if tag == "together":
            group = np.full(lab_p2.shape, -1)
            group[lab_p2 >= 0] = named_p
            cells = lambda t: np.pad(np.repeat(group == t, spt, axis=1), ((0, 0), (0, H.E.shape[1] - group.shape[1] * spt)))
            for t, name in ((0, "woman"), (1, "man")):
                M.write_wav(f"test-talkers-together-{name}-by-channel.wav", M.cut_out(H, cells(t)[:, :group.shape[1] * spt].astype(float)))
            paint(H.E, [(cells(0), (220, 60, 60)), (cells(1), (60, 120, 230))], "test-talkers-together-by-channel.png",
                  "Each channel in each tick, colored by the group that the repetition it follows puts it in")
        if tag == "apart":
            group = np.full(lab_c.shape, -1)
            group[lab_c >= 0] = named
            for t, name in ((0, "woman"), (1, "man")):
                M.write_wav(f"test-talkers-apart-{name}-by-channel.wav", M.cut_out(H, np.repeat(group == t, spt, axis=1).astype(float)))
            cells = lambda t: np.repeat(group == t, spt, axis=1)
            pad = H.E.shape[1] - cells(0).shape[1]
            paint(H.E, [(np.pad(cells(0), ((0, 0), (0, pad))), (220, 60, 60)), (np.pad(cells(1), ((0, 0), (0, pad))), (60, 120, 230))],
                  "test-talkers-apart-by-channel.png", "Each channel in each tick, colored by the group its own time difference puts it in")
        paint(H.E, [(own == 0, (220, 60, 60)), (own == 1, (60, 120, 230))], f"test-talkers-{tag}-truth.png",
              "Whose sound is stronger in each cell: red the woman, blue the man (known because each was also recorded alone)")
        groups, labs = (ks, lab_d) if tag == "apart" else (pitched, lab_p)
        how = "direction" if tag == "apart" else "Pitch"
        paint(H.E, [(H.units[u]["clear"], (220, 60, 60) if t == 0 else (60, 120, 230)) for u, t in zip(groups, labs)], f"test-talkers-{tag}-sorted.png",
              f"The units, colored by the group their {how} puts them in; gray cells are in no sorted unit")
        M.write_wav(f"test-talkers-{tag}.wav", lr)
        for t, name in ((0, "woman"), (1, "man")):
            M.write_wav(f"test-talkers-{tag}-{name}-alone.wav", alone[t])
            share = sum([M.unit_share(H, u) for u, g in zip(groups, labs) if g == t] or [np.zeros(H.E.shape)])
            M.write_wav(f"test-talkers-{tag}-{name}-sorted.wav", M.cut_out(H, np.clip(share, 0, 1)))
        res["texts"] = [open(os.path.join(HERE, "speech", v, "txt.done.data")).read().split("\n")[(i + 9 * j) % 40].split('"')[1] for j, (v, d) in enumerate(who)]
    return res


def _sort_job(job):
    return sort_units(*job)


def talkers():
    with Pool(12) as pool:
        rows = pool.map(_sort_job, [(c, i) for c in range(len(CASES)) for i in range(MIXES)])
    out = {"cases": [], "mixtures_per_case": MIXES}
    mean = lambda rs, f: round(float(np.mean([f(r) for r in rs])), 2)
    for c, (label, who) in enumerate(CASES):
        rs = [r for r in rows if r["case"] == label]
        row = {"case": label, "talkers": len(who), "units_per_second": mean(rs, lambda r: r["units"] / r["seconds"]),
               "in_units": mean(rs, lambda r: r["in_units"]), "purity": mean(rs, lambda r: r["purity"]),
               "units_mostly_one_talker": mean(rs, lambda r: r["units_mostly_one_talker"]),
               "before_db": round(float(np.mean([r["before_db"] for r in rs])), 1),
               "ideal_db": round(float(np.mean([r["ideal_db"] for r in rs])), 1), "ideal_kept": mean(rs, lambda r: r["ideal_kept"])}
        for how in ("by_direction", "by_pitch", "by_direction_per_channel", "by_pitch_per_channel"):
            got = [r[how] for r in rs if how in r]
            if got:
                row[how] = {"power_with_its_own_talker": mean(got, lambda g: g["power_with_its_own_talker"]),
                            "after_db": round(float(np.mean([g["after_db"] for g in got])), 1), "kept": mean(got, lambda g: g["kept"]),
                            "units_sorted": mean(got, lambda g: g["units_sorted"]), "mixtures": len(got)}
        out["cases"].append(row)
    out["demo_apart"] = sort_units(0, 3, True)
    out["demo_together"] = sort_units(1, 3, True)
    return out


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "prepare":
        prepare(sys.argv[2])
        sys.exit()
    T = json.load(open(OUT_JSON)) if os.path.exists(OUT_JSON) else {}
    for name in (sys.argv[1:] or ["noise", "real", "speech", "talkers"]):
        T[name] = globals()[name]()
        json.dump(T, open(OUT_JSON, "w"), indent=1)
        print(name, json.dumps(T[name])[:3000])
