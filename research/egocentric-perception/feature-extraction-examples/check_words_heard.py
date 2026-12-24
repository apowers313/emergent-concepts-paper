"""Where do the words get lost between a recorded sentence and the sound generated from its candidates?
Makes one clip for each step of the way, for a machine listener (machine_listener.py) to write down, and
tabulates what it wrote.

    python3 check_words_heard.py single        one talker, 40 sentences from each of two voices: the main steps
    python3 check_words_heard.py single-more   the same sentences cut at equal steps, and with a finer tolerance
    python3 check_words_heard.py single-bar    the same sentences with a lower bar for a change event
    python3 check_words_heard.py single-feature  the same sentences with each Feature emitting its own events
    python3 check_words_heard.py two           a woman on the left and a man on the right, 20 mixtures
    python3 check_words_heard.py two-finer     the same mixtures with each candidate's bands given to one talker
    uv run --with faster-whisper python3 machine_listener.py <scratch>/<name>.json <scratch>/<name>.out.json     (for each)
    python3 check_words_heard.py table         -> words-heard.json, and the few clips the page plays -> snd/

The clips (about 150 MB) go to the project's tmp/ladder, not beside the page.
"""
import json
import os
import shutil
import sys
from multiprocessing import Pool

import numpy as np
from scipy import signal

import audio_events as A
import make_audio_examples as M
import make_audio_tests as T
import make_event_examples as E

FS, STEP = A.FS, A.STEP
OUT = os.path.abspath(os.path.join(M.HERE, "..", "..", "..", "tmp", "ladder"))
RUNS = {"single": "voice", "single-more": "voice", "single-bar": "voice", "single-feature": "voice", "two": "talker", "two-finer": "talker"}
PAGE_SENTENCES = (("slt", 1), ("slt", 7), ("bdl", 3), ("bdl", 12))      # the four sentences the page plays
PAGE_MIXTURE = 3                                                        # and the two-talker mixture it plays
PAGE_STEPS = ("noise in 18 bands, smooth", "cut out: every cell where this talker is the stronger", "alone, generated from its candidates")
NO_BANDS = tuple(k for k in A.ALL if k != "bands")


def text(voice, n):
    return open(os.path.join(M.HERE, "speech", voice, "txt.done.data")).read().split("\n")[n - 1].split('"')[1]


def save(folder, name, x):
    path = os.path.join(OUT, folder, name + ".wav")
    M.write_wav(path, x)                # an absolute path is used as it is
    return path


def noise_in_bands(x, smooth_hz=16.0, seed=0):
    """The form of speech people are known to understand without practice: in each of the 18 bands the loudness
    contour, followed up to 16 times a second, carried by noise.  Made with ordinary filters, not with the page's
    generators, so it is a yardstick for the listener and not a test of the page."""
    noise = np.random.default_rng(seed).standard_normal(len(x))
    low = signal.butter(2, smooth_hz, fs=FS, output="sos")
    y = np.zeros(len(x))
    for lo, hi in zip(A.BAND_EDGES[:-1], A.BAND_EDGES[1:]):
        band = signal.butter(3, [lo, hi], btype="band", fs=FS, output="sos")
        contour = np.maximum(signal.sosfiltfilt(low, np.abs(signal.hilbert(signal.sosfiltfilt(band, x)))), 0.0)
        carrier = signal.sosfiltfilt(band, noise)
        y += contour * carrier / np.sqrt(np.mean(carrier ** 2))
    return y


def one_talker(job):
    voice, n = job
    x, _ = T.sentence(voice, n)
    lr, _ = T.mics([(x, 0.0, 1.5)])
    dur = lr.shape[1] / FS
    H = A.hear(lr)
    clips = {"recorded": lr, "noise in 18 bands, smooth": noise_in_bands(lr.mean(0))}
    for name, how, use in (("events", {}, A.ALL), ("events, noise only", {}, E.NO_PITCH), ("every 20 ms", {"every": 4}, A.ALL),
                           ("events, no band levels", {}, NO_BANDS)):
        clips[name] = A.generate(E.cut(H, how), dur, use)
    return [{"wav": save("single", f"{voice}-{n}-{k}", y), "text": text(voice, n), "rung": name, "voice": voice, "n": n}
            for k, (name, y) in enumerate(clips.items())]


def one_talker_more(job):
    """Is it the events that lose the words, or how few candidates there are?  The same number of candidates
    cut at equal steps instead of at events, and events with a finer tolerance."""
    voice, n = job
    x, phones = T.sentence(voice, n)
    lr, _ = T.mics([(x, 0.0, 1.5)])
    dur = lr.shape[1] / FS
    H = A.hear(lr)
    spoken = [(a, b) for a, b, p in phones if p != "pau"]
    secs = spoken[-1][1] - spoken[0][0]
    rows = []
    for k, (name, how) in enumerate((("events, half the tolerance", {"change_db": 2.0}), ("every 40 ms", {"every": 8}), ("every 55 ms", {"every": 11}),
                                     ("every 80 ms", {"every": 16}))):
        X = E.cut(H, how)
        rows.append({"wav": save("single-more", f"{voice}-{n}-{k}", A.generate(X, dur)), "text": text(voice, n), "rung": name, "voice": voice,
                     "n": n, "per_second": len(E.lengths_of(X)) / secs})
    return rows


def one_talker_bar(job):
    """Does a lower bar for a change event bring the words back?  Events with the sound's own movement left
    out of the bar (CHANGE_K 0), at 4, 2 and 1 dB."""
    voice, n = job
    x, phones = T.sentence(voice, n)
    lr, _ = T.mics([(x, 0.0, 1.5)])
    dur = lr.shape[1] / FS
    H = A.hear(lr)
    spoken = [(a, b) for a, b, p in phones if p != "pau"]
    secs = spoken[-1][1] - spoken[0][0]
    old, A.CHANGE_K = A.CHANGE_K, 0.0
    try:
        cuts = [(f"events, {db:g} dB only", E.cut(H, {"change_db": db})) for db in (4.0, 2.0, 1.0)]
    finally:
        A.CHANGE_K = old
    return [{"wav": save("single-bar", f"{voice}-{n}-{k}", A.generate(X, dur)), "text": text(voice, n), "rung": name, "voice": voice,
             "n": n, "per_second": len(E.lengths_of(X)) / secs} for k, (name, X) in enumerate(cuts)]


def one_talker_own(job):
    """Each Feature with its own events, in place of every Feature cut at the same moments: as moves and holds,
    as held values only, at half the tolerance, and every 20 ms reading as it is for comparison."""
    voice, n = job
    x, phones = T.sentence(voice, n)
    lr, _ = T.mics([(x, 0.0, 1.5)])
    dur = lr.shape[1] / FS
    S = A.follow(A.hear(lr))
    spoken = [(a, b) for a, b, p in phones if p != "pau"]
    secs = spoken[-1][1] - spoken[0][0]
    rows = []
    for k, (name, how, scale) in enumerate((("each Feature's own events", A.ramps, 1.0), ("each Feature's own events, held values only", A.steps, 1.0),
                                            ("each Feature's own events, half the tolerance", A.ramps, 0.5), ("every 20 ms, as read", None, 1.0))):
        F = [A.feature_events(s_, how, scale) for s_ in S]
        by_kind = E.per_second(F, secs)
        rows.append({"wav": save("single-feature", f"{voice}-{n}-{k}", E.made(F, dur)), "text": text(voice, n), "rung": name, "voice": voice, "n": n,
                     "per_second": by_kind["total"], "by_kind": by_kind})
    return rows


def span(r):
    a = int(round(r["time"] / STEP))
    return a, a + int(round(r["_len"] / STEP))


def two_talkers(i):
    label, who = T.CASES[0]             # a woman 40 degrees to the left, a man 30 degrees to the right
    sents = [(i + 9 * j) % 40 + 1 for j in range(2)]
    lr, alone = T.mics([(T.sentence(v, s)[0], d, 1.5) for (v, d), s in zip(who, sents)], seed=100 + i)
    dur = lr.shape[1] / FS
    H = A.hear(lr)
    X = A.extract(H, moves=False)
    Pk = np.stack([T.cell_power(a) for a in alone])      # whose power is in each cell: known, each was recorded alone
    stronger = Pk.argmax(0)
    recs, e, dirs, eb, dirb, where = [], [], [], [], [], []
    for x in X:
        own = H.sources[x["_source"]]["own"]
        for r in x["stretches"]:
            a, b = span(r)
            m = own[:, a:b]
            recs.append(r)
            e.append([Pk[t][:, a:b][m].sum() for t in range(2)])
            dirs.append(r["locus"]["direction"])
            for band, deg in enumerate(r["locus"]["direction_by_band"]):
                if deg is not None:
                    mb = m & (A.BAND_OF == band)[:, None]
                    eb.append([Pk[t][:, a:b][mb].sum() for t in range(2)])
                    dirb.append(deg)
                    where.append((len(recs) - 1, band))
    e, eb = np.array(e), np.array(eb)
    by_truth = e.argmax(1)                                # each stretch to the talker most of its power came from
    by_direction = T.best_naming(np.asarray(T.k_means(dirs, 2)), e, 2)
    band_group = T.best_naming(np.asarray(T.k_means(dirb, 2)), eb, 2)
    bands_of = {}                                         # stretch number -> {band: talker}
    for (j, band), g in zip(where, band_group):
        bands_of.setdefault(j, {})[band] = int(g)

    def share_of(r):
        a, b = span(r)
        src = H.sources[r["_source"]]
        return a, b, np.clip(src["power"].mean(0)[:, a:b] / (H.P.mean(0)[:, a:b] + 1e-12), 0, 1)

    def cut_stretches(named, t):
        share = np.zeros(H.E.shape)
        for r, g in zip(recs, named):
            if g == t:
                a, b, s = share_of(r)
                share[:, a:b] += s
        return M.cut_out(H, np.clip(share, 0, 1))

    def cut_bands(t):
        share = np.zeros(H.E.shape)
        for j, r in enumerate(recs):
            a, b, s = share_of(r)
            keep = np.isin(A.BAND_OF, [band for band, g in bands_of.get(j, {}).items() if g == t])
            share[keep, a:b] += s[keep]
        return M.cut_out(H, np.clip(share, 0, 1))

    def subset(keep):
        """The sources with only the stretches (or the bands of stretches) that `keep` lets through."""
        out, j = [], 0
        for x in X:
            mine = []
            for r in x["stretches"]:
                k = keep(j, r)
                j += 1
                if k is not None:
                    mine.append(k)
            if mine:
                out.append(dict(x, stretches=mine))
        return out

    def only_bands(j, r, t):
        mine = [band for band, g in bands_of.get(j, {}).items() if g == t]
        if not mine:
            return None
        ch, lo = dict(r["channels"]), dict(r["locus"])
        ch["bands"] = [v if band in mine else None for band, v in enumerate(ch["bands"])]
        if "follows" in ch:
            ch["follows"] = [v if band in mine else None for band, v in enumerate(ch["follows"])]
        return dict(r, channels=ch, locus=lo)

    rows = []
    for t, name in ((0, "woman"), (1, "man")):
        clips = {
            "alone, recorded": alone[t],
            "alone, generated from its candidates": A.generate(A.extract(A.hear(alone[t]), moves=False), dur),
            "both together": lr,
            "cut out: every cell where this talker is the stronger": M.cut_out(H, (stronger == t).astype(float)),
            "cut out: stretches mostly this talker's": cut_stretches(by_truth, t),
            "cut out: stretches sorted by Direction": cut_stretches(by_direction, t),
            "cut out: bands of stretches sorted by their direction": cut_bands(t),
            "generated: stretches mostly this talker's": A.generate(subset(lambda j, r: r if by_truth[j] == t else None), dur),
            "generated: stretches sorted by Direction": A.generate(subset(lambda j, r: r if by_direction[j] == t else None), dur),
            "generated: bands of stretches sorted by their direction": A.generate(subset(lambda j, r: only_bands(j, r, t)), dur),
        }
        rows += [{"wav": save("two", f"{i}-{name}-{k}", y), "text": text(who[t][0], sents[t]), "rung": rung, "talker": name, "mixture": i}
                 for k, (rung, y) in enumerate(clips.items())]
    return rows


def two_talkers_finer(i):
    """Through the generators, with the bands of each candidate given to one talker: by the candidates' own
    direction in each band, and by the truth (the talker stronger in that band of that candidate)."""
    label, who = T.CASES[0]
    sents = [(i + 9 * j) % 40 + 1 for j in range(2)]
    lr, alone = T.mics([(T.sentence(v, s)[0], d, 1.5) for (v, d), s in zip(who, sents)], seed=100 + i)
    dur = lr.shape[1] / FS
    H = A.hear(lr)
    Pk = np.stack([T.cell_power(a) for a in alone])
    rows = []
    for cut_name, X in (("stretches", A.extract(H, moves=False)), ("every 20 ms", A.extract(H, moves=False, every=4))):
        eb, dirb, where, recs = [], [], [], []
        for x in X:
            own = H.sources[x["_source"]]["own"]
            for r in x["stretches"]:
                a, b = span(r)
                recs.append(r)
                for band, deg in enumerate(r["locus"]["direction_by_band"]):
                    if deg is not None:
                        mb = own[:, a:b] & (A.BAND_OF == band)[:, None]
                        eb.append([Pk[t][:, a:b][mb].sum() for t in range(2)])
                        dirb.append(deg)
                        where.append((id(r), band))
        eb = np.array(eb)
        ways = {"sorted by their direction": T.best_naming(np.asarray(T.k_means(dirb, 2)), eb, 2), "each given to the talker stronger in it": eb.argmax(1)}
        for way, group in ways.items():
            if cut_name == "stretches" and way == "sorted by their direction":
                continue                # already in the first run
            mine = {}
            for (rid, band), g in zip(where, group):
                mine.setdefault((rid, int(g)), []).append(band)
            for t, name in ((0, "woman"), (1, "man")):
                out = []
                for x in X:
                    keep = []
                    for r in x["stretches"]:
                        bands = mine.get((id(r), t))
                        if bands:
                            ch = dict(r["channels"])
                            ch["bands"] = [v if band in bands else None for band, v in enumerate(ch["bands"])]
                            if "follows" in ch:
                                ch["follows"] = [v if band in bands else None for band, v in enumerate(ch["follows"])]
                            keep.append(dict(r, channels=ch))
                    if keep:
                        out.append(dict(x, stretches=keep))
                rung = f"generated: bands of {cut_name}, {way}" if cut_name == "stretches" else f"generated: {cut_name}, bands {way}"
                rows.append({"wav": save("two-finer", f"{i}-{name}-{len(rows)}", A.generate(out, dur)), "text": text(who[t][0], sents[t]),
                             "rung": rung, "talker": name, "mixture": i, "per_second": sum(len(x["stretches"]) for x in out) / dur})
    return rows


def table():
    """What the listener got, by step: the share of the spoken words, and in how many clips it got four fifths."""
    out = {"listener": "faster-whisper small.en", "sentences_per_voice": 40, "mixtures": T.MIXES, "steps": {}, "examples": {}, "clips": {}}
    for run, by in RUNS.items():
        rows = json.load(open(os.path.join(OUT, run + ".out.json")))
        for rung in dict.fromkeys(r["rung"] for r in rows):
            cell = out["steps"].setdefault(run.split("-")[0], {}).setdefault(rung, {})
            for g in sorted({r[by] for r in rows}):
                rs = [r for r in rows if r["rung"] == rung and r[by] == g]
                cell[g] = {"words": round(sum(r["right"] for r in rs) / sum(r["words"] for r in rs), 2),
                           "mostly_right": sum(r["right"] >= 0.8 * r["words"] for r in rs), "clips": len(rs)}
                if rs[0].get("per_second"):
                    cell[g]["per_second"] = round(float(np.mean([r["per_second"] for r in rs])), 1)
                if rs[0].get("by_kind"):
                    cell[g]["by_kind"] = {k: round(float(np.mean([r["by_kind"].get(k, 0) for r in rs])), 1) for k in rs[0]["by_kind"]}
        for r in rows:                      # what was written down for the clips the page plays
            on_page = (r.get("voice"), r.get("n")) in PAGE_SENTENCES or r.get("mixture") == PAGE_MIXTURE
            if on_page:
                key = f"{r['voice']}-{r['n']}" if "voice" in r else r["talker"]
                out["examples"].setdefault(key, {"text": r["text"], "heard": {}})["heard"][r["rung"]] = {"heard": r["heard"], "right": r["right"], "words": r["words"]}
                if r["rung"] in PAGE_STEPS:
                    name = "ev-heard-" + key + "-" + "".join(c if c.isalnum() else "-" for c in r["rung"]).strip("-").replace("--", "-") + ".wav"
                    shutil.copy(r["wav"], os.path.join(M.SND, name))
                    out["clips"].setdefault(key, {})[r["rung"]] = name
    json.dump(out, open(os.path.join(M.HERE, "words-heard.json"), "w"), indent=1)
    for kind, steps in out["steps"].items():
        for rung, cell in steps.items():
            print(kind.ljust(7), rung.ljust(72), "  ".join(f"{g} {c['words']:.0%} ({c['mostly_right']}/{c['clips']})" for g, c in cell.items()))


if __name__ == "__main__":
    which = sys.argv[1]
    if which == "table":
        table()
        sys.exit()
    os.makedirs(os.path.join(OUT, which), exist_ok=True)
    fn = {"single": one_talker, "single-more": one_talker_more, "single-bar": one_talker_bar, "single-feature": one_talker_own, "two": two_talkers, "two-finer": two_talkers_finer}[which]
    jobs = [(v, n) for v in ("slt", "bdl") for n in range(1, 41)] if which.startswith("single") else list(range(T.MIXES))
    with Pool(12) as pool:
        rows = [r for part in pool.map(fn, jobs) for r in part]
    json.dump(rows, open(os.path.join(OUT, which + ".json"), "w"), indent=1)
    print(which, len(rows), "clips")
