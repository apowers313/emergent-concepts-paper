"""Examples and tests for the event-based hearing part of index.html: the extractors of audio_events.py, with the
rules of current_audio_extractors.py, run on the example sound, on recordings of real places, on speech and on
several talkers, and the generators turn the extracted values back into sound.

Run:  python3 make_event_examples.py              (everything)
      python3 make_event_examples.py examples     (or: noise, real, speech, talkers, generate, generate-own)
Writes img/ev-*.png, snd/ev-*.wav and event-examples.json, which add_event_sections.py turns into the page.
Pictures of single measurements (pitch, the two-microphone comparison, flutter, echoes) are still made by
make_audio_examples.py.  Needs numpy, scipy, PIL only."""
import json
import os
import sys
from multiprocessing import Pool
from types import SimpleNamespace

import numpy as np
from PIL import Image

import audio_events as A
import make_audio_examples as M
import make_audio_tests as T
import current_audio_extractors as C     # changes A: sources that go on, the Tone of each band

FS, STEP = M.FS, A.STEP
SWITCH_ON = 0.2                  # seconds of faint noise put in front of a recording of a real place
OUT_JSON = os.path.join(M.HERE, "event-examples.json")
PAL = [(60, 120, 230), (240, 150, 40), (40, 170, 90), (220, 60, 60), (160, 90, 200), (0, 170, 180), (230, 200, 40), (240, 110, 170)]


# ---------- showing ----------
def shown(rec, *keys):
    """A candidate as the page prints it: nothing internal, and only the named values if any are named."""
    out = {k: v for k, v in rec.items() if not k.startswith("_")}
    if keys:
        out["channels"] = {k: v for k, v in rec["channels"].items() if k in keys}
        out["locus"] = {k: v for k, v in rec["locus"].items() if k in keys or (k != "direction_by_band" and not set(keys) & set(A.PLACE + ("direction_by_band",)))}
    return out


def story(src, bands=False):
    """One source as the page tells it: its candidates, the Deltas between them and the time it stopped."""
    return {"candidates": [shown(r) for r in src["stretches"]], "transforms": A.transforms(src["stretches"], bands), "stop": src["stop"],
            "lengths": [r["_len"] for r in src["stretches"]]}


def paint_events(H, X, name, title, w=900, h=290, marks=()):
    """The ear's picture in gray, each source's own cells in its color, and a white line at each of its events
    across the channels it holds there.  marks: (time s, label) written above the picture."""
    E = H.E
    g = np.clip((E - 20) / 60, 0, 1)[..., None] * np.array([150.0, 150, 150]) + 40
    for k, src in enumerate(H.sources):
        g[src["own"]] = 0.35 * g[src["own"]] + 0.65 * np.array(PAL[k % len(PAL)])
    for x in X:
        src = H.sources[x["_source"]]
        for r in x["stretches"]:
            s = int(round(r["time"] / STEP))
            ch = np.nonzero(src["own"][:, s:s + 3].any(1))[0]
            if len(ch):
                g[ch.min():ch.max() + 1, s] = 255
    dur = E.shape[1] * STEP
    im, d, box = M.canvas(w, h, title)
    l, t, r, b = box
    t += 14
    box = (l, t, r, b)
    im.paste(Image.fromarray(g[::-1].astype(np.uint8)).resize((r - l - 1, b - t - 1), Image.NEAREST), (l + 1, t + 1))
    for x0, label in marks:
        d.text((l + x0 / dur * (r - l) + 2, t - 13), label, fill="black", font=M.SMALL)
    M.axes(d, box, "time, s", "frequency, Hz", M.time_ticks(dur, 0.5 if dur <= 5 else 1.0), M.freq_ticks())
    im.save(os.path.join(M.OUT, name))


def band_ticks(marks=(100, 200, 500, 1000, 2000, 5000)):
    pos = np.interp(np.log2(marks), np.log2(A.BAND_HZ), (np.arange(A.N_BANDS) + 0.5) / A.N_BANDS)
    return [(p, f"{m}" if m < 1000 else f"{m // 1000}k") for p, m in zip(pos, marks)]


def kinds_of(X):
    out = {}
    for x in X:
        for r in x["stretches"]:
            for k in r["event"].split("+"):
                out[k] = out.get(k, 0) + 1
    return out


def lengths_of(X):
    return [r["_len"] for x in X for r in x["stretches"]]


# ---------- the example sound ----------
def switched(a, b, where_a, where_b, at=0.9, start=0.1, only=()):
    """A sound that is `a` and then, from `at` seconds into it, `b`: the two are cross-faded over 10 ms.
    where_*: (direction, distance).  `only`: sounds of the example scene to keep underneath."""
    fade = np.clip((np.arange(len(a)) - int(at * FS)) / (0.01 * FS), 0, 1)
    return (M.scene(only=list(only)) + M.hear(M.mix(M.DUR, (start, a * (1 - fade))), *where_a)
            + M.hear(M.mix(M.DUR, (start, b * fade)), *where_b))


def hum(f0=200.0, tilt=1.0, jitter=0.0):
    return 0.3 * M.ramp(M.harmonic(f0, 1.9, tilt=tilt, jitter=jitter), 20)


def burst_then_voice(delay_ms):
    """A short noise and then a voiced sound: the delay between them is what tells "pa" from "ba"."""
    n = M.noise(0.3, 2000.0, 5000.0, seed=6)
    k = int((0.012 + delay_ms / 1000) * FS)
    noise = np.concatenate([0.25 * M.ramp(n[:int(0.012 * FS)], 1), 0.05 * M.ramp(n[int(0.012 * FS):k], 2)])
    voice = 0.3 * M.ramp(M.harmonic(150.0, 0.3, n=20, tilt=0.8), 5)
    quiet = 0.001 * np.random.default_rng(11).standard_normal((2, int(0.8 * FS)))
    return quiet + M.hear(M.mix(0.8, (0.2, noise), (0.2 + delay_ms / 1000, voice)), 0.0, 1.5)


def voicing_track(H, src):
    """How much of the source repeats, in the 40 ms around each step (what the voicing event watches)."""
    out = np.full(H.E.shape[1], np.nan)
    Pm = src["power"].mean(0)
    for s in range(src["start"] + 4, src["stop"] - 3):
        w = Pm[:, s - 4:s + 4].mean(1)
        if w.sum() > 0:
            out[s] = A.repeats(H, w, (s - 4) * A.SPS, (s + 4) * A.SPS, A.gate(src["own"], s - 4, s + 4), fmin=70.0)[1]
    return out


GENERATORS = {"all": A.OWN_MOVES, "bands": ("bands",), "level": ("level",), "center": ("center",), "shape": ("center", "spread", "peak"),
              "pitch": ("pitch",), "harmonicity": ("pitch", "harmonicity"), "follows": ("bands", "pitch", "harmonicity", "follows"),
              "glide": ("center",), "rise": ("rise_time",), "direction": ("direction",),
              "leveldiff": ("level_difference",), "by_band": ("bands", "pitch", "direction_by_band")}
ROUND = {"level": 1, "spread": 2, "harmonicity": 2, "pitch": 1, "glide": 1, "flutter_rate": 1, "flutter_depth": 2, "direction": 1, "level_difference": 1,
         "agreement": 2, "follows": 1, "tone": 1, "tone_share": 2}


def tidy(name, x):
    """A value as the page prints it."""
    kind = A.kind_of(name)
    if kind == "time_difference":
        return round(x / 5) * 5.0
    return round(x, ROUND[kind]) + 0.0 if kind in ROUND else int(round(x))


def snapshot(fe, t):
    """Every Feature's value at one moment, read from its own items: channels and locus."""
    v = {k: A.value_at(items, t, A.kind_of(k) in A.PERCENT) for k, items in fe["features"].items()}
    v = {k: tidy(k, x) for k, x in v.items() if x is not None}
    ch = {k: v[k] for k in A.SCALARS if k in v}
    ch["bands"] = [v.get(f"band_{b + 1}") for b in range(A.N_BANDS)]
    if "pitch" in ch:
        ch["follows"] = [v.get(f"follows_{b + 1}") for b in range(A.N_BANDS)]
    if any(f"tone_{b + 1}" in v for b in range(A.N_BANDS)):
        ch["tones"] = [v.get(f"tone_{b + 1}") for b in range(A.N_BANDS)]
        ch["tone_shares"] = [v.get(f"tone_share_{b + 1}") for b in range(A.N_BANDS)]
    if fe["rise_time"] is not None:
        ch["rise_time"] = fe["rise_time"]
    lo = {k: v[k] for k in A.PLACE if k in v}
    lo["direction_by_band"] = [v.get(f"direction_band_{b + 1}") for b in range(A.N_BANDS)]
    return {"time": round(t, 3), "locus": lo, "channels": ch}


def story(fe, at=None):
    """One source as the page tells it: each Feature's own items, how many events that is, and every Feature's
    value once the first ones have settled (60 ms in, unless `at` says otherwise)."""
    t = min(fe["start"] + 0.06 if at is None else at, fe["stop"] - 0.011)
    return {"start": fe["start"], "stop": fe["stop"], "rise_time": fe["rise_time"], "features": fe["features"],
            "events": A.count_events(fe), "first": dict(snapshot(fe, t), time=fe["start"])}


def change_of(fe, at=1.0):
    """What one source did around `at`: every Feature's value before and after, and each Feature that moved
    there as a Delta: its type, the change in its value, and how long the change took."""
    moves = []
    for name, items in fe["features"].items():
        mv = [it for it in items if it["to"] != it["from"] and it["time"] < at + 0.1 and it["time"] + it["duration"] > at - 0.06]
        kind = A.kind_of(name)
        if not mv:
            continue
        net = mv[-1]["to"] - mv[0]["from"]
        gone = abs(np.log2(mv[-1]["to"] / mv[0]["from"])) >= np.log2(1 + A.TOL[kind]) if kind in A.PERCENT else abs(net) >= A.TOL[kind]
        if gone:
            moves.append({"type": name.upper(), "value": round(net, 2) + 0.0, "duration": round(mv[-1]["time"] + mv[-1]["duration"] - mv[0]["time"], 3),
                          "time": mv[0]["time"]})
    return {"before": snapshot(fe, at - 0.12), "after": snapshot(fe, at + 0.2), "moves": moves, "features": fe["features"], "start": fe["start"], "stop": fe["stop"]}


def own(H, by_band=False, how=A.ramps, scale=1.0):
    """Every source of a recording with each Feature as its own events."""
    return C.own(H, by_band, how, scale)


def made(F, dur, use=A.OWN_MOVES):
    """Sound generated from the Features' own events alone."""
    return C.made(F, dur, use)


def paint_features(rows, name, title, t0, t1, w=900, marks=()):
    """One row for each Feature: where it held (a level line), where it moved (a sloping line), and a tick where
    it started and stopped.  rows: (label, unit, items).  Each row has its own scale, printed at the right."""
    rh = 44
    im, d, box = M.canvas(w, 42 + rh * len(rows) + 64, title)
    l, t, r, b = 215, 42, w - 130, 42 + rh * len(rows)
    X = lambda u: l + (np.clip(u, t0, t1) - t0) / (t1 - t0) * (r - l)
    for x0, label in marks:
        d.line([X(x0), t - 4, X(x0), b], fill=(215, 215, 215))
        d.text((X(x0) + 2, t - 15), label, fill=(110, 110, 110), font=M.SMALL)
    for k, (label, unit, items) in enumerate(rows):
        top, bot = t + k * rh + 7, t + (k + 1) * rh - 7
        d.line([l, t + (k + 1) * rh, r, t + (k + 1) * rh], fill=(225, 225, 225))
        d.text((l - 8, (top + bot) / 2), label, fill="black", font=M.SMALL, anchor="rm")
        its = [it for it in items if it["time"] < t1 and it["time"] + it["duration"] > t0]
        if not its:
            continue
        vals = [v for it in its for v in (it["from"], it["to"])]
        lo, hi = min(vals), max(vals)
        Y = (lambda v: (top + bot) / 2) if hi == lo else (lambda v: bot - (v - lo) / (hi - lo) * (bot - top))
        d.text((r + 6, (top + bot) / 2), ("%g %s" % (lo, unit)) if hi == lo else ("%g to %g %s" % (lo, hi, unit)), fill=(90, 90, 90), font=M.SMALL, anchor="lm")
        for i, it in enumerate(its):
            a, e = it["time"], it["time"] + it["duration"]
            moved = it["to"] != it["from"]
            d.line([X(a), Y(it["from"]), X(e), Y(it["to"])], fill=(200, 30, 30) if moved else (30, 70, 200), width=3)
            first = i == 0 or round(its[i - 1]["time"] + its[i - 1]["duration"], 3) != a
            last = i == len(its) - 1 or its[i + 1]["time"] != round(e, 3)
            if first and a >= t0:
                d.line([X(a), top - 4, X(a), bot + 4], fill="black")
            if last and e <= t1:
                d.line([X(e), top - 4, X(e), bot + 4], fill=(120, 120, 120))
    d.rectangle([l, t, r, b], outline=(90, 90, 90))
    step = 0.5 if t1 - t0 > 1.2 else 0.1
    for u in np.arange(np.ceil(t0 / step) * step, t1 + 1e-9, step):
        d.line([X(u), b, X(u), b + 4], fill="black")
        d.text((X(u), b + 6), ("%.1f" % u).rstrip("0").rstrip("."), fill="black", font=M.SMALL, anchor="ma")
    d.text(((l + r) / 2, b + 22), "time, s", fill="black", font=M.SMALL, anchor="ma")
    d.text((58, b + 40), "blue: the Feature holds a value     red: it moves from one value to another     black tick: it starts     gray tick: it stops",
           fill=(70, 70, 70), font=M.SMALL)
    im.save(os.path.join(M.OUT, name))


def band_name(b):
    return "%d-%d Hz" % (round(A.BAND_EDGES[b - 1]), round(A.BAND_EDGES[b]))


def examples():
    EX = {}
    H = A.hear(M.scene())
    F = own(H)
    names = ["hum", "knock 1", "knock 2", "whistle", "knock 3", "hiss", "knock 4"]
    assert len(F) == len(names), [f["start"] for f in F]
    by = dict(zip(names, F))
    EX["scene"] = {"sources": [{"name": n, "start": f["start"], "stop": f["stop"], "events": A.count_events(f)} for n, f in by.items()],
                   "true": {k: dict(direction=v[0], distance=v[1], **M.true_cues(*v)) for k, v in M.SOURCES.items()},
                   "share_of_power_owned": round(float(sum(s["power"].mean(0).sum() for s in H.sources) / H.P.mean(0).sum()), 3)}
    for n in ("hum", "knock 1", "whistle", "hiss"):
        EX[n] = story(by[n])
        M.write_wav(f"ev-cut-{n.replace(' ', '')}.wav", A.cut_out(H, H.sources[by[n]["_source"]]))
    M.write_wav("scene.wav", H.lr)
    for key, use in GENERATORS.items():
        M.write_wav(f"ev-gen-{key}.wav", made(F, M.DUR, use))
    back = own(A.hear(made(F, M.DUR)))
    hb = snapshot(min(back, key=lambda f: abs(f["start"] - 0.115)), 0.5)
    h0 = snapshot(by["hum"], 0.5)
    pick = lambda c: {**{k: c["channels"].get(k) for k in ("level", "center", "spread", "pitch", "harmonicity", "bands")},
                      **{k: c["locus"][k] for k in ("time_difference", "level_difference")}}
    EX["round_trip"] = {"emitted": pick(h0), "heard_again": pick(hb), "sources": [len(F), len(back)],
                        "events": [sum(sum(A.count_events(f).values()) for f in F), sum(sum(A.count_events(f).values()) for f in back)]}
    paint_events(H, [], "ev-sources.png", "The sources found, each in its own color")
    g = np.clip((H.E - 20) / 60, 0, 1)[..., None] * np.array([150.0, 150, 150]) + 40
    lev = lambda c: np.array([M.FLOOR_DB if v is None else v for v in c["channels"]["bands"]], float)
    M.curves([lev(EX["hum"]["first"]), lev(EX["whistle"]["first"]), lev(snapshot(by["hiss"], 1.4))], "ev-bands.png", 1,
             "Level in each of the 18 bands, at one moment", xlabel="frequency, Hz", xticks=band_ticks(), lo=30, hi=75,
             labels=("hum", "whistle, as it starts", "hiss"), ylabel="level, dB")
    f = {n: by[n]["features"] for n in by}
    paint_features([("hum: Level", "dB", f["hum"]["level"]), ("hum: Pitch", "Hz", f["hum"]["pitch"]),
                    ("first knock: Level", "dB", f["knock 1"]["level"]),
                    ("whistle: Center", "Hz", f["whistle"]["center"]), ("whistle: band " + band_name(12), "dB", f["whistle"]["band_12"]),
                    ("whistle: band " + band_name(14), "dB", f["whistle"]["band_14"]),
                    ("hiss: Level", "dB", f["hiss"]["level"]), ("hiss: band " + band_name(17), "dB", f["hiss"]["band_17"])],
                   "ev-own-events.png", "The example sound: eight of its Features, each with its own events", 0.0, M.DUR)

    # one value changes 0.9 s into the hum: the Features that move each emit a move, and say how long it took
    far, near = (-40.0, 2.0), (-40.0, 1.0)
    cases = {"closer": switched(hum(), hum(), far, near), "higher": switched(hum(), hum(225.0), far, far),
             "dull": switched(hum(), hum(tilt=2.0), far, far), "moved": switched(hum(), hum(), far, (-20.0, 2.0)),
             "out_of_tune": switched(hum(), hum(jitter=0.25), far, far)}
    EX["changes"] = {}
    for key, lr in cases.items():
        Fc = own(A.hear(lr))
        EX["changes"][key] = change_of(Fc[0])
        M.write_wav(f"ev-change-{key}.wav", lr)
        M.write_wav(f"ev-change-{key}-gen.wav", made(Fc, M.DUR))
        if key == "higher":
            fc = Fc[0]["features"]
            paint_features([("Pitch", "Hz", fc["pitch"]), ("Center", "Hz", fc["center"]), ("Peak", "Hz", fc["peak"]), ("Level", "dB", fc["level"]),
                            ("band " + band_name(3), "dB", fc["band_3"]), ("band " + band_name(4), "dB", fc["band_4"])],
                           "ev-change.png", "A hum that rises from 200 to 225 Hz at 1.0 s: only the Features that change emit", 0.0, M.DUR)
    assert all(any(m["type"] == t for m in EX["changes"][k]["moves"]) for k, t in
               (("closer", "LEVEL"), ("higher", "PITCH"), ("dull", "SPREAD"), ("moved", "DIRECTION"), ("out_of_tune", "HARMONICITY"))), \
        {k: [m["type"] for m in v["moves"]] for k, v in EX["changes"].items()}

    # voicing: a noise and then a voiced sound, 10 ms and 60 ms apart
    EX["voicing"] = {}
    tracks = []
    for delay in (10, 60):
        lr = burst_then_voice(delay)
        Hv = A.hear(lr)
        Fv = own(Hv)
        EX["voicing"][str(delay)] = [story(x) for x in Fv]
        M.write_wav(f"ev-voicing-{delay}.wav", lr)
        tracks.append(np.nan_to_num(np.nanmax([voicing_track(Hv, s) for s in Hv.sources], 0), nan=0.0))
        if delay == 60:
            paint_events(Hv, [], "ev-voicing-picture.png", "A noise, and 60 ms later a voiced sound", w=620, h=250)
            fv = Fv[0]["features"]
            paint_features([("Harmonicity", "", fv["harmonicity"]), ("Pitch", "Hz", fv.get("pitch", [])), ("Level", "dB", fv["level"])],
                           "ev-voicing-own.png", "The 60 ms case: Harmonicity moves, and the Pitch starts when the voice does", 0.15, 0.6, w=620)
    M.curves(tracks, "ev-voicing.png", 0.8, "Share of the sound that repeats", lo=0, hi=1, yfmt="{:.1f}",
             labels=("voiced 10 ms after the noise", "60 ms after"), ylabel="Harmonicity")

    # a hiss whose loudness swells gently, four times a second
    t = M.times(1.6)
    soft = M.scene(only=[]) + M.hear(M.mix(M.DUR, (0.2, 0.3 * M.ramp(M.noise(1.6, 3000, 6000, seed=9) * (0.87 + 0.13 * np.cos(2 * np.pi * 4.0 * t)), 5))), 70.0, 2.0)
    Ff = own(A.hear(soft))
    EX["flutter"] = story(Ff[0], at=Ff[0]["start"] + 1.0)
    M.write_wav("ev-flutter.wav", soft)
    M.write_wav("ev-flutter-gen.wav", made(Ff, M.DUR))

    # two hums that start together at different places: one unit, and what its bands say
    two = M.scene(only=[]) + M.hear(M.mix(M.DUR, (0.1, hum())), -40.0, 2.0) + M.hear(M.mix(M.DUR, (0.1, 0.6 * hum(245.0))), 30.0, 2.0)
    F2 = own(A.hear(two))
    EX["two_hums"] = dict(story(F2[0], at=0.6), sources=len(F2))
    M.write_wav("ev-two-hums.wav", two)
    M.write_wav("ev-two-hums-gen.wav", made(F2, M.DUR))
    sounding = [(v, hz) for v, hz in zip(EX["two_hums"]["first"]["locus"]["direction_by_band"], A.BAND_HZ) if v is not None]
    M.bars([v for v, hz in sounding], [f"{int(round(hz))} Hz" for v, hz in sounding], "ev-two-hums.png",
           "Two hums that start together: the direction each sounding band gives (bars rise from -60)", ylabel="degrees", lo=-60, hi=60, yfmt="{:+.0f}", w=900)

    # a ring: two steady tones that are not overtones of one note, dying away, as a struck dish gives
    t = M.times(1.4)
    ring = M.ramp((np.sin(2 * np.pi * 2250.0 * t) + 0.7 * np.sin(2 * np.pi * 4750.0 * t)) * np.exp(-t / 0.4), 2)
    rl = M.scene(only=[]) + M.hear(M.mix(M.DUR, (0.3, 0.2 * ring)), 0.0, 2.0)
    Fr = own(A.hear(rl))
    loud = max(Fr, key=lambda f: max(it["from"] for it in f["features"]["level"]))
    EX["ring"] = dict(story(loud, at=loud["start"] + 0.3), sources=len(Fr))
    toned = sorted((k for k in loud["features"] if k.startswith("tone_") and not k.startswith("tone_share_")), key=lambda k: int(k[5:]))
    toned = [k for k in toned if sum(it["duration"] for it in loud["features"][k]) >= 0.5]       # the Tones that last
    assert len(toned) == 2 and "pitch" not in loud["features"], (toned, sorted(loud["features"]))
    M.write_wav("ev-ring.wav", rl)
    M.write_wav("ev-ring-bands.wav", made(Fr, M.DUR, ("bands",)))
    M.write_wav("ev-ring-gen.wav", made(Fr, M.DUR))
    fr = loud["features"]
    paint_features([("Level", "dB", fr["level"])]
                   + [row for k in toned for b in [int(k[5:])] for row in
                      (("band " + band_name(b), "dB", fr["band_%d" % b]), ("its Tone", "Hz", fr[k]), ("the Tone's share", "", fr["tone_share_%d" % b]))],
                   "ev-tone.png", "A ring of two steady tones, 2,250 and 4,750 Hz: the bands that hold them, each with its Tone", 0.2, 1.8)

    # a walker: four footfalls, each nearer and further round to the front
    path = [(50.0, 4.0), (42.0, 3.2), (30.0, 2.4), (12.0, 1.6)]
    wl = 0.001 * np.random.default_rng(42).standard_normal((2, int(M.DUR * FS)))
    for t0, (d, r) in zip(M.KNOCK_TIMES, path):
        wl = wl + M.hear(M.mix(M.DUR, (t0, M.knock(seed=1))), d, r)
    Fw = own(A.hear(wl))
    EX["walker"] = {"true": [{"direction": d, "distance": r} for d, r in path], "footfalls": [story(x, at=x["start"]) for x in Fw],
                    "starts": [x["start"] for x in Fw], "stops": [x["stop"] for x in Fw]}
    EX["settings"] = {"merge_ms": A.MERGE * M.STEP_MS, "grid_ms": A.GRID * M.STEP_MS, "bands": A.N_BANDS, "band_edges_hz": [int(round(v)) for v in A.BAND_EDGES],
                      "change_db": A.CHANGE_DB, "change_k": A.CHANGE_K, "harm_step": A.HARM_STEP, "pitch_step": A.PITCH_STEP, "move_us": A.MOVE_US,
                      "same_place_us": A.SAME_PLACE_US, "tolerances": dict(A.TOL, follows=C.FOLLOWS_TOL),
                      "current": {"tone_share": C.TONE_SHARE, "tone_k": C.TONE_K, "tone_t_max": C.TONE_T_MAX, "periods": C.PERIODS,
                                  "pitch_hz": [C.PITCH_FMIN, C.PITCH_FMAX], "keep_running_ms": C.KEEP_RUNNING_REACH * M.STEP_MS,
                                  "band_stretch_ms": [int(n * M.STEP_MS) for n in C.STRETCH], "tone_stretch_ms": [int(n * M.STEP_MS) for n in C.TONE_STEPS],
                                  "switch_on_s": SWITCH_ON}}
    return EX


def per_second(F, secs):
    """Events a second that the Features of these sources emit, by kind of Feature, with the total."""
    out = {}
    for f in F:
        for kind, n in A.count_events(f).items():
            out[kind] = out.get(kind, 0) + n / secs
    return dict({k: round(v, 1) for k, v in out.items()}, total=round(sum(out.values()), 1))


# ---------- steady noise has no events ----------
def noise():
    out = {}
    for name, lo, hi in (("a hiss, 3,000 to 6,000 Hz", 3000.0, 6000.0), ("broad noise, 200 to 5,000 Hz", 200.0, 5000.0),
                         ("a low rumble, 100 to 400 Hz", 100.0, 400.0)):
        x = M.mix(11.0, (0.5, 0.3 * M.ramp(M.noise(10.0, lo, hi, seed=3), 5)))
        lr = 0.001 * np.random.default_rng(1).standard_normal((2, int(11.0 * FS))) + M.hear(x, 30.0, 2.0)
        Hn = A.hear(lr)
        X = A.extract(Hn)
        out[name] = {"seconds": 10.0, "sources": len(X), "events_after_the_start": len(lengths_of(X)) - 1, "kinds": kinds_of(X),
                     "own_events_a_second": per_second(own(Hn), 10.0)}
    return out


# ---------- recordings of real places ----------
def one_real(rec):
    name = rec["file"][5:-4]
    lr, _ = T.read_wav(os.path.join(M.SND, rec["file"]))
    lr = lr * 10 ** ((70.0 - np.percentile(M.picture(M.listen(lr)[1]), 95)) / 20)       # a microphone gain
    M.TD_SPAN_US = 800.0                         # the spacing of these microphones is unknown, so look further
    secs = lr.shape[1] / FS
    lead, k = int(SWITCH_ON * FS), int(SWITCH_ON * FS) // A.SPS
    H = A.hear(C.from_switch_on(lr, SWITCH_ON))             # heard from the moment the ear is switched on: what sounds then, starts then
    Pm = H.P.mean(0)[:, k:]
    owned = sum(s["power"].mean(0) for s in H.sources)[:, k:] if H.sources else np.zeros_like(Pm)
    cells = np.any([s["own"] for s in H.sources], 0)[:, k:] if H.sources else np.zeros(Pm.shape, bool)
    by_units = np.any([u["mask"] for u in H.units], 0)[:, k:] if H.units else np.zeros(Pm.shape, bool)
    audible = H.E[:, k:] > M.FLOOR_DB
    stats = {"sources": len(H.sources), "sources_per_second": round(len(H.sources) / secs, 1),
             "share_of_power_owned": round(float(owned.sum() / Pm.sum()), 2),
             "share_of_audible_cells_owned": round(float((cells & audible).sum() / max(audible.sum(), 1)), 2),
             "share_of_audible_cells_in_units": round(float((by_units & audible).sum() / max(audible.sum(), 1)), 2)}
    T.paint(H.E[:, k:], [], f"ev-real-{name}-ear.png", "The ear's picture")
    after = SimpleNamespace(E=H.E[:, k:], sources=[{"own": s["own"][:, k:]} for s in H.sources])
    paint_events(after, [], f"ev-real-{name}-events.png", f"The {len(H.sources)} sources found, each in its own color")
    F = own(H, by_band=True)                        # a band is judged on its own where a later sound lies over a source
    stats["own_events_a_second"] = per_second(F, secs)
    at = [(f, t) for f in F for t in np.arange(f["start"], f["stop"], 0.02)]      # every source at every 20 ms
    stats["share_of_readings_with_pitch"] = round(float(np.mean([bool(A.value_at(f["features"].get("pitch", []), t)) for f, t in at])), 2) if at else None
    agree = [v for v in (A.value_at(f["features"].get("agreement", []), t) for f, t in at) if v is not None]
    stats["median_agreement"] = round(float(np.median(agree)), 2) if agree else None
    share = np.clip(sum(s["power"].mean(0) for s in H.sources) / (H.P.mean(0) + 1e-12), 0, 1) if H.sources else np.zeros_like(H.P.mean(0))
    gain = 1.0 / max(1.0, float(np.abs(lr).max()))  # one gain for the four clips of a place, so that they can be compared by ear
    put = lambda label, y: M.write_wav(f"ev-real-{name}{label}.wav", np.clip(y * gain, -1.0, 1.0))
    put("", lr)
    put("-owned", M.cut_out(H, share)[:, lead:])
    put("-left-over", M.cut_out(H, 1 - share)[:, lead:])
    put("-gen", made(F, secs + SWITCH_ON, tuple(u for u in A.OWN_MOVES if u not in ("direction", "direction_by_band")))[:, lead:])
    best = None
    if F:                                           # the Level of the loudest source: its first items, timed from the recording's start
        loud = max(F, key=lambda f: max(it["from"] for it in f["features"]["level"]))
        best = {"start": round(loud["start"] - SWITCH_ON, 3), "stop": round(loud["stop"] - SWITCH_ON, 3),
                "level": [dict(it, time=round(it["time"] - SWITCH_ON, 3)) for it in loud["features"]["level"][:5]]}
    return {"name": name, "author": rec["author"], "license": rec["license"], "page_url": rec["page_url"], "stats": stats, "record": best}


def real():
    man = json.load(open(os.path.join(M.HERE, "real-recordings.json")))
    with Pool(min(len(man), 10)) as pool:
        return pool.map(one_real, man)


# ---------- speech ----------
def levels(rec):
    return [M.FLOOR_DB if v is None else v for v in rec["channels"]["bands"]]


def one_sentence(job):
    voice, n = job
    x, phones = T.sentence(voice, n)
    lr, _ = T.mics([(x, 0.0, 1.5)])
    H = A.hear(lr)
    X = A.extract(H, moves=False)
    lag = 1.5 / M.SOUND_SPEED
    spoken = [(a + lag, b + lag, p) for a, b, p in phones if p != "pau"]
    t0, t1 = spoken[0][0], spoken[-1][1]
    recs = sorted([r for x_ in X for r in x_["stretches"]], key=lambda r: r["time"])
    ev = np.array(sorted([r["time"] for r in recs] + [x_["stop"] for x_ in X]))
    bounds = np.array(sorted({a for a, b, p in spoken} | {b for a, b, p in spoken}))
    near = lambda e, pts: float(np.mean([np.min(np.abs(e - t)) <= 0.02 for t in pts])) if len(e) else 0.0
    rng = np.random.default_rng(n)
    rand = float(np.mean([near(np.sort(rng.uniform(t0, t1, len(ev))), bounds) for _ in range(20)]))
    kinds, vowels = [], []
    for a, b, p in spoken:
        if p not in T.KIND_OF or b - a < 0.04:
            continue
        mid = (a + b) / 2
        at = [i for i, r in enumerate(recs) if r["time"] <= mid < r["time"] + r["_len"]]
        tok = {"sentence": n, "one": None, "more": None, "run": None}
        if at:
            i = max(at, key=lambda i: recs[i]["channels"]["level"])
            r = recs[i]
            c = r["channels"]
            base = levels(r)
            ref = float(np.mean(base))
            tok["one"] = [v - ref for v in base]
            tok["more"] = tok["one"] + [c["harmonicity"], float("pitch" in c), float(np.log2(r["_len"]))]
            same = [q for q in recs if q["_source"] == r["_source"]]
            j = same.index(r)
            before = same[j - 1] if j > 0 else r
            after = same[j + 1] if j + 1 < len(same) else r
            tok["run"] = tok["more"] + [v - ref for v in levels(before)] + [v - ref for v in levels(after)] + \
                [float(np.log2(before["_len"])), float(np.log2(after["_len"]))]
        kinds.append(dict(tok, vowel=T.KIND_OF[p]))
        if p in T.VOWELS and b - a >= 0.05:
            vowels.append(dict(tok, vowel=p))
    audible = H.E > M.FLOOR_DB
    by_units = np.any([u["mask"] for u in H.units], 0)
    by_sources = np.any([s_["own"] for s_ in H.sources], 0)
    return {"voice": voice, "secs": t1 - t0, "phones": len(spoken), "sources": len(X), "units": len(H.units), "stretches": len(recs),
            "cells": [int((by_units & audible).sum()), int((by_sources & audible).sum()), int(audible.sum())],
            "kinds_of_event": kinds_of(X), "lens": [r["_len"] for r in recs], "bounds": len(bounds), "events": len(ev),
            "hit": near(ev, bounds), "rand": rand, "at_bound": near(bounds, ev), "kinds": kinds, "vowels": vowels,
            "voiced": float(np.mean(["pitch" in r["channels"] for r in recs]))}


def speech():
    out = {}
    x, phones = T.sentence("slt", 1)
    lr, _ = T.mics([(x, 0.0, 1.5)])
    H = A.hear(lr)
    X = A.extract(H, moves=False)
    lag = 1.5 / M.SOUND_SPEED
    paint_events(H, X, "ev-speech-events.png", f"One sentence: {len(X)} sources in color, a white line at each of the {len(lengths_of(X))} events; labeled speech sounds above",
                 marks=[(a + lag, p) for a, b, p in phones if p != "pau"])
    recs = sorted([r for x_ in X for r in x_["stretches"]], key=lambda r: r["time"])
    k = next(i for i, r in enumerate(recs) if "pitch" in r["channels"] and r["_len"] >= 0.04)
    src = next(x_ for x_ in X if recs[k] in x_["stretches"])
    j = src["stretches"].index(recs[k])
    out["sentence"] = {"text": "Author of the danger trail, Philip Steels, etc.", "sources": len(X), "stretches": len(recs),
                       "seconds": round(lr.shape[1] / FS, 2), "run": story({"stretches": src["stretches"][j:j + 3], "stop": src["stop"]}, bands=True)}
    with Pool(12) as pool:
        rows = pool.map(one_sentence, [(v, n) for v in ("slt", "bdl") for n in range(1, 41)])
    for voice in ("slt", "bdl"):
        rs = [r for r in rows if r["voice"] == voice]
        secs = sum(r["secs"] for r in rs)
        kinds = {}
        for r in rs:
            for kk, v in r["kinds_of_event"].items():
                kinds[kk] = kinds.get(kk, 0) + v
        lens = np.concatenate([r["lens"] for r in rs])
        vow = [t for r in rs for t in r["vowels"]]
        knd = [t for r in rs for t in r["kinds"]]
        wb = [r["bounds"] for r in rs]
        out[voice] = {"sentences": len(rs), "seconds_of_speech": round(secs, 1),
                      "speech_sounds_per_second": round(sum(r["phones"] for r in rs) / secs, 1),
                      "units_per_second": round(sum(r["units"] for r in rs) / secs, 1),
                      "sources_per_second": round(sum(r["sources"] for r in rs) / secs, 1),
                      "stretches_per_second": round(sum(r["stretches"] for r in rs) / secs, 1),
                      "events_per_second_by_kind": {kk: round(v / secs, 1) for kk, v in sorted(kinds.items())},
                      "median_stretch_ms": round(float(np.median(lens)) * 1000), "share_of_stretches_with_pitch": round(float(np.mean([r["voiced"] for r in rs])), 2),
                      "boundaries_with_an_event_within_20_ms": round(float(np.average([r["hit"] for r in rs], weights=wb)), 2),
                      "boundaries_with_a_random_moment_within_20_ms": round(float(np.average([r["rand"] for r in rs], weights=wb)), 2),
                      "events_within_20_ms_of_a_boundary": round(float(np.average([r["at_bound"] for r in rs], weights=[r["events"] for r in rs])), 2),
                      "tokens_inside_a_stretch": round(float(np.mean([t["one"] is not None for t in knd])), 2),
                      "share_of_audible_cells_in_units": round(sum(r["cells"][0] for r in rs) / sum(r["cells"][2] for r in rs), 2),
                      "share_of_audible_cells_owned": round(sum(r["cells"][1] for r in rs) / sum(r["cells"][2] for r in rs), 2),
                      "which_vowel": {kk: T.tell_apart(vow, kk) for kk in ("one", "more", "run")},
                      "which_kind": {kk: T.tell_apart(knd, kk) for kk in ("one", "more", "run")}}
    return out


# ---------- several talkers ----------
def sort_talkers(job):
    case, i, want_audio = job
    label, who = T.CASES[case]
    k = len(who)
    parts = [(T.sentence(v, (i + 9 * j) % 40 + 1)[0], d, 1.5) for j, (v, d) in enumerate(who)]
    lr, alone = T.mics(parts, seed=100 + i)
    H = A.hear(lr)
    X = A.extract(H, moves=False)
    Pk = np.stack([T.cell_power(a) for a in alone])                  # (talkers, channels, steps): known because each was recorded alone
    total = Pk.sum((1, 2))
    recs, e, eb, dirs, dirb, pitch = [], [], [], [], [], []
    for x in X:
        own = H.sources[x["_source"]]["own"]
        for r in x["stretches"]:
            a = int(round(r["time"] / STEP))
            b = a + int(round(r["_len"] / STEP))
            m = own[:, a:b]
            recs.append(r)
            e.append([Pk[t][:, a:b][m].sum() for t in range(k)])
            dirs.append(r["locus"]["direction"])
            pitch.append(r["channels"].get("pitch"))
            for band, deg in enumerate(r["locus"]["direction_by_band"]):
                if deg is not None:
                    mb = m & (A.BAND_OF == band)[:, None]
                    eb.append([Pk[t][:, a:b][mb].sum() for t in range(k)])
                    dirb.append(deg)
    e, eb = np.array(e), np.array(eb)
    own_talker = Pk.argmax(0)

    def score(en, groups):
        named = T.best_naming(np.asarray(groups), en, k)
        mine = np.array([en[named == t, t].sum() for t in range(k)])
        other = np.array([en[named == t].sum() - en[named == t, t].sum() for t in range(k)])
        return {"after_db": float(np.mean(10 * np.log10((mine + 1e-12) / (other + 1e-12)))), "kept": float(np.mean(mine / total))}, named

    res = {"case": label, "sources": len(X), "stretches": len(recs), "seconds": lr.shape[1] / FS,
           "owned": float(e.sum() / total.sum()), "purity": float(e.max(1).sum() / e.sum()),
           "mostly_one": float(np.mean(e.max(1) / (e.sum(1) + 1e-12) >= 0.8)),
           "before_db": float(np.mean([10 * np.log10(total[t] / (total.sum() - total[t])) for t in range(k)])),
           "ideal_db": float(np.mean([10 * np.log10(Pk[t][own_talker == t].sum() / (Pk.sum(0)[own_talker == t].sum() - Pk[t][own_talker == t].sum() + 1e-12)) for t in range(k)])),
           "ideal_kept": float(np.mean([Pk[t][own_talker == t].sum() / total[t] for t in range(k)]))}
    res["by_direction"], named = score(e, T.k_means(dirs, k))
    res["by_direction_in_each_band"], _ = score(eb, T.k_means(dirb, k))
    voiced = [j for j, p in enumerate(pitch) if p is not None]
    by_pitch = None
    if k == 2 and len(voiced) >= 2:
        res["by_pitch"], by_pitch = score(e[voiced], T.k_means(np.log2([pitch[j] for j in voiced]), 2))
    if want_audio:
        tag = "apart" if who[0][1] != who[1][1] else "together"
        if tag == "together" and by_pitch is not None:      # in one place Direction says nothing: sort the voiced stretches by Pitch
            recs, named = [recs[j] for j in voiced], by_pitch
        paint_events(H, X, f"ev-talkers-{tag}-sources.png", f"The {len(X)} sources found, each in its color, and their events")
        T.paint(H.E, [(own_talker == 0, (220, 60, 60)), (own_talker == 1, (60, 120, 230))], f"ev-talkers-{tag}-truth.png",
                "Whose sound is stronger in each cell: red the woman, blue the man (known because each was also recorded alone)")
        M.write_wav(f"ev-talkers-{tag}.wav", lr)
        for t, name in ((0, "woman"), (1, "man")):
            M.write_wav(f"ev-talkers-{tag}-{name}-alone.wav", alone[t])
            share = np.zeros(H.E.shape)
            for r, g in zip(recs, named):
                if g == t:
                    a = int(round(r["time"] / STEP))
                    b = a + int(round(r["_len"] / STEP))
                    src = H.sources[r["_source"]]
                    share[:, a:b] += np.clip(src["power"].mean(0)[:, a:b] / (H.P.mean(0)[:, a:b] + 1e-12), 0, 1)
            M.write_wav(f"ev-talkers-{tag}-{name}-sorted.wav", M.cut_out(H, np.clip(share, 0, 1)))
            mine = [dict(x, stretches=[r for r in x["stretches"] if any(r is q and g == t for q, g in zip(recs, named))]) for x in X]
            M.write_wav(f"ev-talkers-{tag}-{name}-gen.wav", A.generate([x for x in mine if x["stretches"]], lr.shape[1] / FS))
        res["texts"] = [open(os.path.join(M.HERE, "speech", v, "txt.done.data")).read().split("\n")[(i + 9 * j) % 40].split('"')[1] for j, (v, d) in enumerate(who)]
    return res


def talkers():
    with Pool(12) as pool:
        rows = pool.map(sort_talkers, [(c, i, False) for c in range(len(T.CASES)) for i in range(T.MIXES)])
    out = {"cases": [], "mixtures_per_case": T.MIXES}
    for label, who in T.CASES:
        rs = [r for r in rows if r["case"] == label]
        row = {"case": label, "talkers": len(who)}
        for key in ("owned", "purity", "mostly_one", "ideal_kept"):
            row[key] = round(float(np.mean([r[key] for r in rs])), 2)
        for key in ("before_db", "ideal_db"):
            row[key] = round(float(np.mean([r[key] for r in rs])), 1)
        row["sources_per_second"] = round(float(np.mean([r["sources"] / r["seconds"] for r in rs])), 1)
        row["stretches_per_second"] = round(float(np.mean([r["stretches"] / r["seconds"] for r in rs])), 1)
        for how in ("by_direction", "by_direction_in_each_band", "by_pitch"):
            got = [r[how] for r in rs if how in r]
            if got:
                row[how] = {"after_db": round(float(np.mean([g["after_db"] for g in got])), 1), "kept": round(float(np.mean([g["kept"] for g in got])), 2)}
        out["cases"].append(row)
    out["demo_apart"] = sort_talkers((0, 3, True))
    out["demo_together"] = sort_talkers((1, 3, True))
    return out


# ---------- the other way: from values back to speech ----------
def band_track(lr):
    return np.maximum(M.db(A.band_sum(M.listen(lr)[1].mean(0))) + 93.0, M.FLOOR_DB)


def alike(a, b):
    """How alike two recordings are in the ear's 18 bands over time: the correlation of their loudness contours,
    band by band, averaged over the bands that sound; and the RMS gap in dB over the cells where either sounds."""
    n = min(a.shape[1], b.shape[1])
    a, b = a[:, :n] - M.FLOOR_DB, b[:, :n] - M.FLOOR_DB
    on = (a > 3) | (b > 3)
    amp = [np.corrcoef(x, y)[0, 1] for x, y in zip(10 ** (a / 20), 10 ** (b / 20)) if x.max() > 10 ** (12 / 20) and y.std() > 0]
    return float(np.mean(amp)), float(np.sqrt(np.mean((a[on] - b[on]) ** 2)))


NO_PITCH = tuple(k for k in A.ALL if k not in ("pitch", "follows", "harmonicity"))
VARIANTS = [   # name, how the sound is cut, what the generators may use
    ("events", {}, A.ALL),
    ("events, twice the tolerance", {"change_db": 8.0}, A.ALL),
    ("slices of 20 ms", {"every": 4}, A.ALL),
    ("events, no Pitch", {}, NO_PITCH),
    ("events, no bands", {}, tuple(k for k in A.ALL if k != "bands")),
    ("slices of 0.1 s, no bands", {"every": 20}, tuple(k for k in A.ALL if k != "bands")),
]


def cut(H, how):
    old = A.CHANGE_DB
    A.CHANGE_DB = how.get("change_db", old)
    try:
        return A.extract(H, moves=False, every=how.get("every"))
    finally:
        A.CHANGE_DB = old


def tokens(lr, phones, n):
    """Each labeled vowel and each labeled speech sound as the ear's 18 band levels over its own span."""
    P = M.listen(lr)[1].mean(0)
    lag = 1.5 / M.SOUND_SPEED
    vow, knd = [], []
    for a, b, p in phones:
        if p == "pau" or p not in T.KIND_OF or b - a < 0.04:
            continue
        lev = np.maximum(M.db(A.band_sum(P[:, int((a + lag) / STEP):int((b + lag) / STEP)].mean(1))) + 93.0, M.FLOOR_DB)
        tok = {"sentence": n, "x": (lev - lev.mean()).tolist()}
        knd.append(dict(tok, vowel=T.KIND_OF[p]))
        if p in T.VOWELS and b - a >= 0.05:
            vow.append(dict(tok, vowel=p))
    return vow, knd


def one_generated(job):
    voice, n, save = job
    x, phones = T.sentence(voice, n)
    lr, _ = T.mics([(x, 0.0, 1.5)])
    dur = lr.shape[1] / FS
    H = A.hear(lr)
    orig = band_track(lr)
    lag = 1.5 / M.SOUND_SPEED
    spoken = [(a, b) for a, b, p in phones if p != "pau"]
    secs = spoken[-1][1] - spoken[0][0]
    out = {"voice": voice, "n": n, "natural": tokens(lr, phones, n), "variants": {}}
    if save:
        M.write_wav(f"ev-speech-{voice}-{n}.wav", lr)
    for name, how, use in VARIANTS:
        X = cut(H, how)
        y = A.generate(X, dur, use)
        r, gap = alike(orig, band_track(y))
        Z = A.extract(A.hear(y), moves=False)
        f_in = [(r_["time"], r_["channels"]["pitch"]) for x_ in X for r_ in x_["stretches"] if "pitch" in r_["channels"]]
        f_out = sorted((r_["time"], r_["channels"]["pitch"]) for z in Z for r_ in z["stretches"] if "pitch" in r_["channels"])
        off = [abs(np.log2(p / min(f_out, key=lambda q: abs(q[0] - t))[1])) * 12 for t, p in f_in] if f_out else []
        out["variants"][name] = {"values_per_second": len(lengths_of(X)) / secs, "contours": r, "gap_db": gap, "tokens": tokens(y, phones, n),
                                 "heard_again_stretches": len(lengths_of(Z)), "stretches": len(lengths_of(X)),
                                 "pitch_off_semitones": float(np.median(off)) if off else None}
        if save:
            M.write_wav(f"ev-speech-{voice}-{n}-{name.replace(', ', '-').replace(' ', '-').replace('.', '')}.wav", y)
            if name == "events" and (voice, n) == ("slt", 1):
                T.paint(M.picture(M.listen(lr)[1]), [], "ev-gen-original.png", "The sentence as recorded")
                T.paint(M.picture(M.listen(y)[1]), [], "ev-gen-events.png", "Generated from the extracted values alone")
    return out


def named_from(natural, made):
    """Share of generated speech sounds given their right name by the class averages of the NATURAL sounds of the
    other sentences, averaged over the classes; and the same for the natural sounds themselves."""
    names = sorted({t["vowel"] for t in natural})
    names = [v for v in names if sum(t["vowel"] == v for t in natural) >= 15]
    Xn = np.array([t["x"] for t in natural if t["vowel"] in names])
    yn = np.array([names.index(t["vowel"]) for t in natural if t["vowel"] in names])
    sn = np.array([t["sentence"] for t in natural if t["vowel"] in names])
    Xm = np.array([t["x"] for t in made if t["vowel"] in names])
    ym = np.array([names.index(t["vowel"]) for t in made if t["vowel"] in names])
    sm = np.array([t["sentence"] for t in made if t["vowel"] in names])
    guess_n, guess_m = np.zeros(len(yn), int), np.zeros(len(ym), int)
    for s in np.unique(sn):
        tr = sn != s
        mu, sd = Xn[tr].mean(0), Xn[tr].std(0) + 1e-9
        means = np.stack([((Xn[tr & (yn == k)] - mu) / sd).mean(0) for k in range(len(names))])
        for X_, s_, g in ((Xn, sn, guess_n), (Xm, sm, guess_m)):
            te = s_ == s
            g[te] = np.argmin(((((X_[te] - mu) / sd)[:, None, :] - means[None]) ** 2).sum(-1), 1)
    bal = lambda g, y: round(float(np.mean([(g[y == k] == k).mean() for k in range(len(names)) if (y == k).any()])), 2)
    return {"generated": bal(guess_m, ym), "natural": bal(guess_n, yn), "by_picking_blindly": round(1 / len(names), 2), "classes": len(names)}


def generate():
    saved = {("slt", 1), ("slt", 7), ("bdl", 3), ("bdl", 12)}
    with Pool(12) as pool:
        rows = pool.map(one_generated, [(v, n, (v, n) in saved) for v in ("slt", "bdl") for n in range(1, 41)])
    out = {"sentences_per_voice": 40, "saved": ["slt-1", "slt-7", "bdl-3", "bdl-12"],
           "texts": {f"{v}-{n}": open(os.path.join(M.HERE, "speech", v, "txt.done.data")).read().split("\n")[n - 1].split('"')[1] for v, n in saved}}
    for voice in ("slt", "bdl"):
        rs = [r for r in rows if r["voice"] == voice]
        nat_v = [t for r in rs for t in r["natural"][0]]
        nat_k = [t for r in rs for t in r["natural"][1]]
        out[voice] = {}
        for name, _, _ in VARIANTS:
            vs = [r["variants"][name] for r in rs]
            off = [v["pitch_off_semitones"] for v in vs if v["pitch_off_semitones"] is not None]
            out[voice][name] = {"values_per_second": round(float(np.mean([v["values_per_second"] for v in vs])), 1),
                                "contours": round(float(np.mean([v["contours"] for v in vs])), 2), "gap_db": round(float(np.mean([v["gap_db"] for v in vs])), 1),
                                "heard_again": round(float(np.sum([v["heard_again_stretches"] for v in vs]) / np.sum([v["stretches"] for v in vs])), 2),
                                "pitch_off_semitones": round(float(np.median(off)), 2) if off else None,
                                "which_vowel": named_from(nat_v, [t for v in vs for t in v["tokens"][0]]),
                                "which_kind": named_from(nat_k, [t for v in vs for t in v["tokens"][1]])}
    return out


OWN_VARIANTS = [("own events", A.ramps, 1.0), ("own events, held values only", A.steps, 1.0), ("own events, half the tolerance", A.ramps, 0.5)]


def one_generated_own(job):
    voice, n, save = job
    x, phones = T.sentence(voice, n)
    lr, _ = T.mics([(x, 0.0, 1.5)])
    dur = lr.shape[1] / FS
    H = A.hear(lr)
    orig = band_track(lr)
    lag = 1.5 / M.SOUND_SPEED
    spoken = [(a + lag, b + lag, p) for a, b, p in phones if p != "pau"]
    secs = spoken[-1][1] - spoken[0][0]
    out = {"voice": voice, "n": n, "natural": tokens(lr, phones, n), "variants": {}}
    for name, how, scale in OWN_VARIANTS:
        F = own(H, how=how, scale=scale)
        y = made(F, dur)
        r, gap = alike(orig, band_track(y))
        mv = [m for f in F for m in A.moves_of(f)]
        out["variants"][name] = {"by_kind": per_second(F, secs), "contours": r, "gap_db": gap, "tokens": tokens(y, phones, n),
                                 "moves": len(mv) / secs, "move_seconds": [m["duration"] for m in mv]}
        if save:
            M.write_wav(f"ev-speech-{voice}-{n}-{name.replace(', ', '-').replace(' ', '-')}.wav", y)
            if name == "own events" and (voice, n) == ("slt", 1):
                T.paint(M.picture(M.listen(y)[1]), [], "ev-gen-own.png", "Generated from the Features' own events alone")
                f = next(f_ for f_ in F if f_["start"] <= 1.42 < f_["stop"])["features"]
                paint_features([("Level", "dB", f["level"]), ("Pitch", "Hz", f.get("pitch", [])), ("Harmonicity", "", f["harmonicity"])]
                               + [("band " + band_name(b), "dB", f.get(f"band_{b}", [])) for b in (3, 9, 10, 12, 16)],
                               "ev-own-speech.png", 'The word "trail" from the sentence: eight Features of the voice, each with its own events', 1.3, 1.75,
                               marks=[(a, p) for a, b, p in spoken if 1.3 <= a < 1.75])
    return out


def generate_own():
    """The speech of generate() made again from each Feature's own events; merged into its results."""
    saved = {("slt", 1), ("slt", 7), ("bdl", 3), ("bdl", 12)}
    with Pool(12) as pool:
        rows = pool.map(one_generated_own, [(v, n, (v, n) in saved) for v in ("slt", "bdl") for n in range(1, 41)])
    out = {}
    for voice in ("slt", "bdl"):
        rs = [r for r in rows if r["voice"] == voice]
        nat_v = [t for r in rs for t in r["natural"][0]]
        nat_k = [t for r in rs for t in r["natural"][1]]
        out[voice] = {}
        for name, _, _ in OWN_VARIANTS:
            vs = [r["variants"][name] for r in rs]
            took = np.array([d for v in vs for d in v["move_seconds"]] or [0.0])
            kinds = sorted({k for v in vs for k in v["by_kind"]})
            out[voice][name] = {"values_per_second": round(float(np.mean([v["by_kind"]["total"] for v in vs]))),
                                "by_kind": {k: round(float(np.mean([v["by_kind"].get(k, 0) for v in vs])), 1) for k in kinds},
                                "contours": round(float(np.mean([v["contours"] for v in vs])), 2), "gap_db": round(float(np.mean([v["gap_db"] for v in vs])), 1),
                                "moves_per_second": round(float(np.mean([v["moves"] for v in vs]))),
                                "move_ms": [int(round(1000 * float(np.percentile(took, q)))) for q in (25, 50, 75)],
                                "which_vowel": named_from(nat_v, [t for v in vs for t in v["tokens"][0]]),
                                "which_kind": named_from(nat_k, [t for v in vs for t in v["tokens"][1]])}
    return out


if __name__ == "__main__":
    EX = json.load(open(OUT_JSON)) if os.path.exists(OUT_JSON) else {}
    for name in (sys.argv[1:] or ["examples", "noise", "real", "speech", "talkers", "generate", "generate-own"]):
        if name == "generate-own":                  # added to the results of generate(), which it leaves as they are
            for voice, rows in generate_own().items():
                EX["generate"][voice].update(rows)
            json.dump(EX, open(OUT_JSON, "w"), indent=1)
            print(name, json.dumps({v: EX["generate"][v]["own events"] for v in ("slt", "bdl")})[:2500])
            continue
        EX[name] = globals()[name]()
        json.dump(EX, open(OUT_JSON, "w"), indent=1)
        print(name, json.dumps(EX[name])[:2500])
