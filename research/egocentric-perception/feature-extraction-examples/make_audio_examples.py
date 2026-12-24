"""Make the example sounds and pictures for the hearing part of index.html.
Every sound is synthesized here, so its pitch, timing and direction are known
exactly, and is "recorded" by two simulated directional microphones.
Run:  python3 make_audio_examples.py
Needs numpy, scipy, PIL only.  Writes img/audio-*.png, snd/*.wav and
audio-examples.json, which add_audio_sections.py turns into the page."""
import json
import os
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from numpy.lib.stride_tricks import sliding_window_view
from scipy import ndimage as ndi
from scipy import signal

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "img")
SND = os.path.join(HERE, "snd")
os.makedirs(OUT, exist_ok=True)
os.makedirs(SND, exist_ok=True)

FS = 16000            # samples per second
SOUND_SPEED = 343.0   # m/s
MIC_GAP = 0.12        # m between the two microphones (made up for the examples)
MIC_AIM = 45.0        # each microphone points this many degrees to its own side
TICK = 0.1            # s of sound per tick (made up for the examples)
N_CH = 40             # frequency channels of the simulated ear
F_LO, F_HI = 100.0, 6500.0
FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
SMALL = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 11)


# ---------- making sounds ----------
def times(dur):
    return np.arange(int(round(dur * FS))) / FS


def ramp(x, ms=5.0):
    """Fade in and out so a sound does not start with a click of its own."""
    n = min(int(ms * FS / 1000), len(x) // 2)
    if n < 1:
        return x
    w = 0.5 - 0.5 * np.cos(np.pi * np.arange(n) / n)
    y = x.copy()
    y[:n] *= w
    y[-n:] *= w[::-1]
    return y


def tone(f, dur, amp=1.0, phase=0.0):
    return amp * np.sin(2 * np.pi * f * times(dur) + phase)


def harmonic(f0, dur, n=10, tilt=1.0, jitter=0.0, seed=4):
    """Partials near k*f0 with amplitude 1/k**tilt, always at the same overall strength.
    jitter moves each overtone off its place by up to that fraction of f0 (out of tune)."""
    off = np.random.default_rng(seed).uniform(-jitter, jitter, n + 1) * f0
    x = np.zeros(len(times(dur)))
    for k in range(1, n + 1):
        f = k * f0 + (off[k] if k > 1 else 0.0)
        if f < FS * 0.45:
            x += tone(f, dur, 1.0 / k ** tilt)
    return 0.42 * x / np.sqrt(np.mean(x ** 2))


def noise(dur, lo=None, hi=None, seed=0):
    x = np.random.default_rng(seed).standard_normal(len(times(dur)))
    if lo or hi:
        band = [lo or 20.0, hi or FS * 0.45]
        sos = signal.butter(4, band, "bandpass", fs=FS, output="sos")
        x = signal.sosfiltfilt(sos, x)
    return x / np.max(np.abs(x))


def sweep(f0, f1, dur):
    """Glide from f0 to f1, equal steps on a log scale."""
    t = times(dur)
    k = np.log(f1 / f0) / dur
    return np.sin(2 * np.pi * f0 * (np.exp(k * t) - 1) / k) if abs(k) > 1e-9 else tone(f0, dur)


def knock(dur=0.06, lo=150.0, hi=3000.0, seed=1):
    """A short impact: band noise that starts at once and dies away."""
    x = noise(dur, lo, hi, seed) * np.exp(-times(dur) / (dur / 5))
    return x / np.max(np.abs(x))


def mix(total, *parts):
    """parts are (start_s, samples); returns their sum on a silent track of `total` seconds."""
    y = np.zeros(int(round(total * FS)))
    for start, x in parts:
        i = int(round(start * FS))
        n = min(len(x), len(y) - i)
        y[i:i + n] += x[:n]
    return y


def db(power):
    return 10 * np.log10(power + 1e-12)


# ---------- the two microphones ----------
def shift_samples(x, delay_s):
    """Delay by any fraction of a sample (phase turn in the frequency domain)."""
    n = len(x)
    f = np.fft.rfftfreq(2 * n, 1 / FS)
    return np.fft.irfft(np.fft.rfft(x, 2 * n) * np.exp(-2j * np.pi * f * delay_s), 2 * n)[:n]


def mic_geometry(direction_deg, distance_m):
    """Path length and directional gain from a source to the left and right microphone.
    Direction 0 is straight ahead, positive is to the right."""
    th = np.deg2rad(direction_deg)
    src = np.array([distance_m * np.sin(th), distance_m * np.cos(th)])
    out = []
    for side in (-1, 1):
        pos = np.array([side * MIC_GAP / 2, 0.0])
        aim = np.deg2rad(side * MIC_AIM)
        v = src - pos
        r = np.linalg.norm(v)
        cosang = (v @ np.array([np.sin(aim), np.cos(aim)])) / r
        out.append((r, 0.5 * (1 + cosang)))          # cardioid pattern
    return out


def hear(x, direction_deg, distance_m):
    """What the two microphones pick up from one source: delayed by its path and
    weakened by distance and by how far off the microphone's axis it lies."""
    (rl, gl), (rr, gr) = mic_geometry(direction_deg, distance_m)
    return np.stack([shift_samples(x, rl / SOUND_SPEED) * gl / rl,
                     shift_samples(x, rr / SOUND_SPEED) * gr / rr])


def true_cues(direction_deg, distance_m):
    (rl, gl), (rr, gr) = mic_geometry(direction_deg, distance_m)
    return {"time_difference_us": round((rl - rr) / SOUND_SPEED * 1e6, 1),      # positive: right ear first
            "level_difference_db": round(20 * np.log10((gr / rr) / (gl / rl)), 2)}  # positive: right ear louder


def write_wav(name, x):
    """x is one track or a (2, n) left-right pair; scaled so nothing clips."""
    x = np.atleast_2d(x)
    y = np.clip(x / max(1.0, np.max(np.abs(x))) * 0.9, -1, 1)
    with wave.open(os.path.join(SND, name), "wb") as f:
        f.setnchannels(len(y))
        f.setsampwidth(2)
        f.setframerate(FS)
        f.writeframes((y.T * 32767).astype("<i2").tobytes())


# ---------- the simulated ear ----------
def erb_space(lo, hi, n):
    """Center frequencies spaced the way the ear's own filters are (Glasberg and Moore scale)."""
    e = lambda f: 21.4 * np.log10(4.37e-3 * f + 1)
    inv = lambda x: (10 ** (x / 21.4) - 1) / 4.37e-3
    return inv(np.linspace(e(lo), e(hi), n))


CF = erb_space(F_LO, F_HI, N_CH)
_BANK = [signal.gammatone(f, "iir", fs=FS) for f in CF]


def ear(x):
    """Split one microphone's signal into N_CH overlapping frequency bands."""
    return np.stack([signal.lfilter(b, a, x) for b, a in _BANK])


def frames(env, ms=5.0):
    """Average a (channels, samples) array over short steps of `ms`."""
    n = int(ms * FS / 1000)
    k = env.shape[-1] // n
    return env[..., :k * n].reshape(env.shape[:-1] + (k, n)).mean(-1)


# ---------- drawing ----------
STOPS = np.array([[8, 8, 30], [70, 20, 110], [170, 45, 110], [240, 120, 50], [252, 230, 150]], float)


def colors(v):
    """0..1 to a dark-to-bright color scale."""
    v = np.clip(v, 0, 1) * (len(STOPS) - 1)
    i = np.minimum(v.astype(int), len(STOPS) - 2)
    f = (v - i)[..., None]
    return STOPS[i] * (1 - f) + STOPS[i + 1] * f


def two_sided(v):
    """-1..1 to blue-gray-red."""
    v = np.clip(v, -1, 1)[..., None]
    g = np.full(v.shape[:-1] + (3,), 235.0)
    return np.where(v > 0, g + v * (np.array([200, 30, 30]) - g), g - v * (np.array([30, 70, 200]) - g))


def canvas(w, h, title):
    im = Image.new("RGB", (w, h), "white")
    d = ImageDraw.Draw(im)
    if title:
        d.text((58, 6), title, fill="black", font=FONT)
    return im, d, (58, 28, w - 14, h - 40)      # plot box: left, top, right, bottom


def axes(d, box, xlabel, ylabel, xticks, yticks):
    """xticks and yticks are lists of (position 0..1, label); y runs upward."""
    l, t, r, b = box
    d.rectangle([l, t, r, b], outline=(90, 90, 90))
    for p, s in xticks:
        x = l + p * (r - l)
        d.line([x, b, x, b + 4], fill="black")
        d.text((x, b + 6), s, fill="black", font=SMALL, anchor="ma")
    for p, s in yticks:
        y = b - p * (b - t)
        d.line([l - 4, y, l, y], fill="black")
        d.text((l - 6, y), s, fill="black", font=SMALL, anchor="rm")
    d.text(((l + r) / 2, b + 22), xlabel, fill="black", font=SMALL, anchor="ma")
    if ylabel:
        lab = Image.new("RGBA", (200, 16), (0, 0, 0, 0))
        ImageDraw.Draw(lab).text((100, 8), ylabel, fill="black", font=SMALL, anchor="mm")
        lab = lab.rotate(90, expand=True)
        d._image.paste(lab, (2, int((t + b) / 2) - 100), lab)


def time_ticks(dur, step=None):
    step = step or (0.1 if dur <= 0.6 else 0.2 if dur <= 1.5 else 0.5)
    return [(s / dur, f"{s:.1f}".rstrip("0").rstrip(".") if step >= 0.1 else f"{s:.2f}")
            for s in np.arange(0, dur + 1e-9, step)]


def freq_ticks(marks=(100, 200, 500, 1000, 2000, 5000)):
    pos = np.interp(marks, CF, np.linspace(0, 1, N_CH))
    return [(p, f"{m}" if m < 1000 else f"{m // 1000}k") for p, m in zip(pos, marks)]


def heat(a, name, dur, title="", yticks=None, ylabel="frequency, Hz", xlabel="time, s", lo=None, hi=None,
         paint=colors, w=620, h=250, xticks=None, lines=()):
    """a is (rows, columns) with row 0 drawn at the bottom."""
    im, d, box = canvas(w, h, title)
    l, t, r, b = box
    lo = np.percentile(a, 5) if lo is None else lo
    hi = np.percentile(a, 99.5) if hi is None else hi
    v = (a - lo) / (hi - lo + 1e-12) if paint is colors else a / (hi + 1e-12)
    pic = Image.fromarray(paint(v[::-1]).astype(np.uint8)).resize((r - l - 1, b - t - 1), Image.NEAREST)
    im.paste(pic, (l + 1, t + 1))
    for x0, color in lines:                       # vertical marks at times in seconds
        x = l + x0 / dur * (r - l)
        d.line([x, t, x, b], fill=color)
    axes(d, box, xlabel, ylabel, xticks or time_ticks(dur), yticks if yticks is not None else freq_ticks())
    im.save(os.path.join(OUT, name))


def curves(ys, name, dur, title="", ylabel="", lo=None, hi=None, w=620, h=190, xlabel="time, s", xticks=None,
           palette=((30, 70, 200), (200, 30, 30), (20, 130, 40), (120, 120, 120)), labels=(), yfmt="{:.0f}"):
    """Line plot of one or more equally long tracks against time."""
    ys = [np.asarray(y, float) for y in ys]
    lo = min(y.min() for y in ys) if lo is None else lo
    hi = max(y.max() for y in ys) if hi is None else hi
    im, d, box = canvas(w, h, title)
    l, t, r, b = box
    for y, c in zip(ys, palette):
        n = len(y)
        cols = np.linspace(0, n - 1, (r - l)).astype(int)        # one point per pixel column
        pts = [(l + i, b - (np.clip(y[k], lo, hi) - lo) / (hi - lo + 1e-12) * (b - t)) for i, k in enumerate(cols)]
        d.line(pts, fill=c, width=1)
    x = r                                             # legend on the title line, right to left
    for s, c in list(zip(labels, palette))[::-1]:
        d.text((x, 8), s, fill=c, font=SMALL, anchor="ra")
        x -= d.textlength(s, font=SMALL) + 14
    axes(d, box, xlabel, ylabel, xticks or time_ticks(dur), [(0, yfmt.format(lo)), (0.5, yfmt.format((lo + hi) / 2)), (1, yfmt.format(hi))])
    im.save(os.path.join(OUT, name))


# ---------- the sound scene ----------
DUR = 2.0
SOURCES = {   # name: (direction in degrees, distance in m).  Direction 0 is straight ahead, positive is right.
    "hum": (-40.0, 2.0), "knocks": (30.0, 3.0), "whistle": (0.0, 2.5), "hiss": (70.0, 2.0)}
KNOCK_TIMES = (0.3, 0.7, 1.1, 1.5)


def dry(hum_f0=200.0, hum_tilt=1.0, hiss_rate=4.0, knock_gain=1.0):
    """The four sounds before they travel to the microphones, each on its own 2 s track."""
    t = times(0.8)
    return {
        "hum": mix(DUR, (0.1, 0.3 * ramp(harmonic(hum_f0, 1.9, tilt=hum_tilt), 20))),
        "knocks": mix(DUR, *[(s, knock_gain * knock(seed=k + 1)) for k, s in enumerate(KNOCK_TIMES)]),
        "whistle": mix(DUR, (0.78, 0.4 * ramp(sweep(1500, 3000, 0.25), 10))),
        "hiss": mix(DUR, (1.2, 0.3 * ramp(noise(0.8, 3000, 6000, seed=9) * (0.8 + 0.2 * np.cos(2 * np.pi * hiss_rate * t)), 5))),
    }


def scene(where=None, head=0.0, only=None, **kw):
    """The two-microphone recording.  `where` overrides source positions, `head` turns the robot's head."""
    pos = {**SOURCES, **(where or {})}
    lr = 0.001 * np.random.default_rng(42).standard_normal((2, int(DUR * FS)))     # faint microphone noise
    for name, x in dry(**kw).items():
        if only is None or name in only:
            d, r = pos[name]
            lr = lr + hear(x, d - head, r)
    return lr


STEP_MS = 5.0
STEPS_PER_TICK = int(TICK * 1000 / STEP_MS)


def listen(lr):
    """Both microphones through the ear.  Returns the band signals (2, channels, samples) and the
    power in each channel in 5 ms steps (2, channels, steps)."""
    bands = np.stack([ear(lr[0]), ear(lr[1])])
    return bands, frames(bands ** 2, STEP_MS)


def picture(P):
    """The ear's picture: level in dB in each channel and step, the two microphones averaged."""
    return db(P.mean(0)) + 93.0


# ---------- dividing the sound into units ----------
FLOOR_DB = 32.0     # below this a channel counts as silent
RISE_DB = 6.0       # a rise of this much within 40 ms is a leading edge
FALL_DB = 3.0       # a unit ends in a channel when the level is back within this much of what was there before
JOIN_STEPS = 6      # leading edges that begin within 30 ms of each other are one unit
SKIRT_DB = 30.0     # a cell this far below the strongest channel near it is that channel's skirt, not a sound
RANGE_S = 1.0       # a rise must also stand out from what its channel has been doing over this many seconds
RANGE_K = 4.0       # by this many robust standard deviations


def leading_edges(E, back=8):
    """Cells where a channel's level has jumped up: the start of something new.  The jump must be at
    least RISE_DB, and it must also stand out from what this channel's level has been doing lately: by
    RANGE_K robust standard deviations above the usual rise of the last RANGE_S seconds.  Without that
    second test steady noise sets off about two false starts a second.
    Also returns the smoothed picture and, for every cell, the lowest level of the 40 ms before it."""
    S = ndi.uniform_filter(E, (3, 3), mode="nearest")      # average over neighbors so one channel's flicker does not count
    before = np.full_like(S, 1e9)
    for k in range(1, back + 1):
        before[:, k:] = np.minimum(before[:, k:], S[:, :-k])
    before[:, 0] = S[:, 0]
    rise = S - before
    n = int(RANGE_S * 1000 / STEP_MS)
    past = sliding_window_view(np.pad(rise, ((0, 0), (n, 0)), mode="edge")[:, :-1], n, axis=1)[:, :, ::4]
    usual = np.median(past, axis=2)
    spread = 1.48 * np.median(np.abs(past - usual[..., None]), axis=2)
    strong = S >= ndi.maximum_filter(S, (17, 1)) - SKIRT_DB     # not the faint skirt of a loud neighbor
    need = np.maximum(RISE_DB, usual + RANGE_K * spread) if RANGE_K > 0 else RISE_DB
    return (rise >= need) & (S > FLOOR_DB) & strong, S, before, strong


def units(E, skip=0):
    """Leading edges that touch are one edge, and edges that begin within 30 ms of each other are one unit.
    In each of its channels a unit runs until the level is back to what the channel carried before.
    Nothing may start in the first `skip` steps (a run-in for a recording that begins in mid-sound).
    Returns dicts with a (channels, steps) mask."""
    edge, S, before, strong = leading_edges(E)
    edge[:, :skip] = False
    lab, n = ndi.label(ndi.binary_dilation(edge, np.ones((5, 9), bool)))      # slack: 2 channels, 20 ms
    starts = {u: np.nonzero(((lab == u) & edge).any(0))[0][0] for u in range(1, n + 1)}
    groups = []                                                                 # edges that begin together
    for u in sorted(starts, key=starts.get):
        if groups and starts[u] - starts[groups[-1][0]] <= JOIN_STEPS:
            groups[-1].append(u)
        else:
            groups.append([u])
    out = []
    for g in groups:
        mine = np.isin(lab, g) & edge
        mask = np.zeros(E.shape, bool)
        old = np.zeros(E.shape)
        for c in np.unique(np.nonzero(mine)[0]):
            t0 = np.nonzero(mine[c])[0][0]
            base = max(before[c, t0], FLOOR_DB - FALL_DB)
            t = t0
            while t < E.shape[1] and (t < t0 + 2 or S[c, t] > base + FALL_DB):
                t += 1
            mask[c, t0:t] = True
            old[c, t0:t] = before[c, t0]
        mask &= strong
        if mask.any(1).sum() >= 5:
            out.append({"mask": mask, "old": old, "start": int(np.nonzero(mask.any(0))[0][0])})
    for k, u in enumerate(out):            # where a later sound has risen over an earlier one, the cell is the later one's
        later = np.zeros(E.shape, bool)
        for v in out[k + 1:]:
            later |= v["mask"]
        u["clear"] = u["mask"] & ~later
    return out


def paint_units(E, us, name, title):
    """The ear's picture in gray with each unit's cells in its own color; where two overlap the later one shows."""
    g = np.clip((E - 20) / 60, 0, 1)[..., None] * np.array([150.0, 150, 150]) + 40
    pal = [(60, 120, 230), (240, 150, 40), (40, 170, 90), (220, 60, 60), (160, 90, 200), (0, 170, 180), (230, 200, 40), (240, 110, 170)]
    for k, u in enumerate(us):
        g[u["mask"]] = 0.35 * g[u["mask"]] + 0.65 * np.array(pal[k % len(pal)])
    heat(g / 255, name, E.shape[1] * STEP_MS / 1000, title, paint=lambda v: v * 255, lo=0, hi=1)


# ---------- measuring a unit ----------
def tick_cells(u, tick):
    """The unit's cells in one tick that no later sound covers."""
    m = np.zeros_like(u["mask"])
    m[:, tick * STEPS_PER_TICK:(tick + 1) * STEPS_PER_TICK] = u["clear"][:, tick * STEPS_PER_TICK:(tick + 1) * STEPS_PER_TICK]
    return m


def new_power(P, u, m):
    """Power that belongs to the unit in the cells m: what is there now minus what was there before it began."""
    old = np.where(u["old"] > FLOOR_DB, 10 ** ((u["old"] - 93.0) / 10), 0.0)
    return np.maximum(P - old, 0) * m


def gate_of(m, s0, s1):
    """Stretch a unit's cells in steps s0..s1 to one on-off value per sample, so that samples under a
    later sound can be left out."""
    return np.repeat(m[:, s0:s1], int(STEP_MS * FS / 1000), axis=1).astype(float)


_FOLLOW = signal.butter(4, 1200.0, fs=FS, output="sos")


def followed(bands, c, t0, t1, gate=None):
    """Channel c of both microphones as a nerve fiber's firing can follow it: the positive half of the
    wave with detail faster than about 1,200 Hz smoothed away, so that low channels keep their wave and
    high channels keep only their rise and fall of loudness.  Mean removed.  Also returns the size of the
    unsmoothed signals, to measure against."""
    pad = min(t0, 240)
    raw = np.maximum(bands[:, c, t0 - pad:t1], 0)
    fine = signal.sosfilt(_FOLLOW, raw, axis=-1)[:, pad:]
    raw = raw[:, pad:]
    g = 1.0 if gate is None else gate[c]
    fine = (fine - fine.mean(1, keepdims=True)) * g
    raw = (raw - raw.mean(1, keepdims=True)) * g
    return fine, np.sqrt((raw ** 2).sum(1)) + 1e-12


def periodicity(bands, weights, t0, t1, gate=None, fmin=60.0, fmax=1300.0):
    """Repetition in the unit's channels between sample t0 and t1.  What the nerve can follow of each
    channel is compared with a delayed copy of itself; the comparison is added up over channels.
    Returns (pitch in Hz, how much of the sound repeats 0..1, the summed curve, the per-channel curves,
    the delays in s)."""
    lags = np.arange(int(FS / fmax), int(FS / fmin) + 1)
    rows = np.zeros((N_CH, len(lags)))
    for c in np.nonzero(weights > 0)[0]:
        fine, size = followed(bands, c, t0, t1, gate)
        for x, n in zip(fine, size):
            rows[c] += signal.correlate(x, x, "full")[len(x) - 1:][lags] / n ** 2 / 2
    total = (rows * weights[:, None]).sum(0) / (weights.sum() + 1e-12)
    low = np.nonzero(total < 0.3)[0]                 # skip the first slope down from "no delay at all"
    if len(low) == 0 or low[0] >= len(total) - 2:
        return 0.0, 0.0, total, rows, lags / FS
    best = total[low[0]:].max()
    k = low[0] + int(np.argmax(total[low[0]:]))
    for j in range(low[0] + 1, len(total) - 1):      # the first clear peak, not a later multiple of it
        if total[j] >= 0.9 * best and total[j] >= total[j - 1] and total[j] >= total[j + 1]:
            k = j
            break
    a, b, c = total[k - 1], total[k], total[min(k + 1, len(total) - 1)]
    fine = lags[k] + (0.5 * (a - c) / (a - 2 * b + c) if abs(a - 2 * b + c) > 1e-12 else 0.0)
    return FS / fine, float(total[k]), total, rows, lags / FS


TD_SPAN_US = 450.0   # the largest time difference looked for; 12 cm of air is 350


def between_ears(bands, weights, t0, t1, gate=None, span_us=None, step_us=2.0):
    """Slide what the nerve can follow of the right microphone against the left one, channel by channel,
    and find the shift at which they agree best.  Returns (time difference in microseconds, positive when
    the right microphone hears it first; the summed curve; the per-channel curves; the shifts; and the
    agreement 0..1 at the best shift: how alike the two sides are once lined up)."""
    span_us = span_us or TD_SPAN_US
    shifts = np.arange(-span_us, span_us + 1e-9, step_us) * 1e-6
    n = t1 - t0
    f = np.fft.rfftfreq(n, 1 / FS)
    turn = np.exp(2j * np.pi * f[None, :] * shifts[:, None])
    rows = np.zeros((N_CH, len(shifts)))
    own = np.zeros(N_CH)
    for c in np.nonzero(weights > 0)[0]:
        fine, size = followed(bands, c, t0, t1, gate)
        L, R = np.fft.rfft(fine[0]), np.fft.rfft(fine[1])
        rows[c] = (turn * (L * np.conj(R))[None, :]).sum(1).real / n * 2 / (size[0] * size[1])
        own[c] = np.sqrt((fine[0] ** 2).sum() * (fine[1] ** 2).sum()) / (size[0] * size[1])
    total = (rows * weights[:, None]).sum(0) / (weights.sum() + 1e-12)
    k = int(np.argmax(total))
    agreement = float((rows[:, k] * weights).sum() / ((own * weights).sum() + 1e-12))
    return float(shifts[k] * 1e6), total, rows, shifts * 1e6, min(agreement, 1.0)


def direction_from(time_difference_us):
    return float(np.rad2deg(np.arcsin(np.clip(time_difference_us * 1e-6 * SOUND_SPEED / MIC_GAP, -1, 1))))


def flutter(P, u, s1, span=100):
    """Slow rise and fall of a unit's loudness over the last half second before step s1.
    Returns (rate in Hz, depth 0..1, the loudness track, the spectrum, its rates) or None if too short."""
    if s1 - u["start"] < span:
        return None
    free = u["clear"][:, s1 - span:s1].all(1)            # channels no later sound touched in that time
    if free.sum() < 3:
        return None
    amp = np.sqrt(new_power(P.mean(0), u, u["mask"])[free, s1 - span:s1].sum(0))
    spec = np.abs(np.fft.rfft((amp - amp.mean()) * np.hanning(span), 8 * span)) / (span * 0.25 * amp.mean() + 1e-12)
    rates = np.fft.rfftfreq(8 * span, STEP_MS / 1000)
    ok = (rates >= 1.5) & (rates <= 40)
    k = int(np.argmax(spec * ok))
    return float(rates[k]), float(spec[k]), amp, spec, rates


def sharpened(w):
    """Level in each channel minus the average of its neighbors up to three channels away on each side:
    what is left stands out from its surroundings along the frequency axis."""
    lev = np.maximum(db(w), db(w.max()) - 40.0)
    k = np.ones(7) / 6.0
    k[3] = 0.0
    return lev - ndi.convolve1d(lev, k, mode="nearest")


def peak_of(w):
    """The frequency that stands out most from its neighbors, and by how many dB."""
    sh = sharpened(w)
    c = int(np.argmax(sh))
    if 0 < c < N_CH - 1 and sh[c - 1] - 2 * sh[c] + sh[c + 1] < 0:
        off = 0.5 * (sh[c - 1] - sh[c + 1]) / (sh[c - 1] - 2 * sh[c] + sh[c + 1])
    else:
        off = 0.0
    lf = np.log2(CF)
    lev = db(w)
    if lev[c] < max(lev[max(c - 2, 0)], lev[min(c + 2, N_CH - 1)]) + 3.0:       # the edge of a flat band is not a peak
        return float(CF[c]), 0.0
    return float(2 ** (lf[c] + off * (lf[min(c + 1, N_CH - 1)] - lf[max(c - 1, 0)]) / 2)), float(sh[c])


def measure(bands, P, u, tick):
    """The features of one unit in one tick, or None if the unit has no cells in it."""
    m = tick_cells(u, tick)
    if not m.any():
        return None
    s0, s1 = tick * STEPS_PER_TICK, (tick + 1) * STEPS_PER_TICK
    t0, t1 = int(round(tick * TICK * FS)), int(round((tick + 1) * TICK * FS))
    new = np.stack([new_power(P[0], u, m), new_power(P[1], u, m)])           # (2, channels, steps)
    w = new.mean(0).sum(1) / STEPS_PER_TICK                                   # mean power per channel
    if w.sum() <= 0:                                                          # nothing here is new: all of it was there before
        return None
    lf = np.log2(CF)
    center = (w * lf).sum() / w.sum()
    track = new.mean(0)[:, s0:s1]
    cols = track.sum(0) > 0.05 * track.sum(0).max()
    cen_t = (track[:, cols] * lf[:, None]).sum(0) / track[:, cols].sum(0)
    glide = np.polyfit(np.nonzero(cols)[0] * STEP_MS / 1000, cen_t, 1)[0] if cols.sum() >= 6 else 0.0
    gate = gate_of(m, s0, s1)
    pitch, strength, _, _, _ = periodicity(bands, w, t0, t1, gate)
    td, _, _, _, agreement = between_ears(bands, w, t0, t1, gate)
    peak_hz, peak_db = peak_of(w)
    out = {
        "level": round(float(db(w.sum()) + 93.0), 1),
        "center": round(float(2 ** center), 0),
        "spread": round(float(np.sqrt((w * (lf - center) ** 2).sum() / w.sum())), 2),
        "harmonicity": round(strength, 2),
        "glide": round(float(glide), 1),
        "time_difference": round(td / 5) * 5.0,
        "level_difference": round(float(db(new[1].sum()) - db(new[0].sum())), 1),
    }
    if strength >= 0.5:
        out["pitch"] = round(float(pitch), 0)
    if peak_db >= 3.0:
        out["peak"] = round(peak_hz / 5) * 5.0
    steps = np.nonzero(u["mask"].any(0))[0]
    onset, offset = bool(s0 <= u["start"] < s1), bool(s0 <= steps[-1] < s1 and steps[-1] < P.shape[-1] - 2)
    if onset:                                   # how fast it rose: time to come within 3 dB of its early peak
        rise = new_power(P.mean(0), u, u["mask"])[:, u["start"]:u["start"] + 20].sum(0)
        out["attack"] = round(float((np.argmax(rise >= rise.max() / 2) + 1) * STEP_MS), 0)
        if "since_last" in u:
            out["since_last"] = round(u["since_last"], 3)
    if offset:
        out["duration"] = round(float((steps[-1] - u["start"] + 1) * STEP_MS / 1000), 2)
    fl = flutter(P, u, s1)
    if fl and fl[1] >= 0.1:
        out["flutter_rate"], out["flutter_depth"] = round(fl[0], 1), round(fl[1], 2)
    cells = np.nonzero(m)
    return {"channels": out, "cell_count": int(m.sum()), "locus": [int(round(cells[0].mean())), int(round(cells[1].mean())) - s0],
            "onset": onset, "offset": offset, "direction": round(direction_from(td), 1), "agreement": round(agreement, 2)}


class Heard:
    """A recording after the ear: band signals, power, the ear's picture and its units."""
    def __init__(self, lr):
        self.lr = lr
        self.bands, self.P = listen(lr)
        self.E = picture(self.P)
        self.units = units(self.E)
        for prev, u in zip(self.units, self.units[1:]):
            u["since_last"] = (u["start"] - prev["start"]) * STEP_MS / 1000

    def unit(self, start_s):
        u = min(self.units, key=lambda u: abs(u["start"] * STEP_MS / 1000 - start_s))
        assert abs(u["start"] * STEP_MS / 1000 - start_s) < 0.05, (start_s, [v["start"] for v in self.units])
        return u

    def feats(self, start_s, tick):
        return measure(self.bands, self.P, self.unit(start_s), tick)

    def weights(self, start_s, tick):
        u = self.unit(start_s)
        m = tick_cells(u, tick)
        return new_power(self.P.mean(0), u, m).sum(1), m


# ---------- turning what was extracted back into sound ----------
SPS = int(STEP_MS * FS / 1000)      # samples in one 5 ms step
BANK_GAIN = 1.4                     # what the 40 overlapping channels come to when they are added up again


def cut_out(H, share):
    """The part of a recording that lies in some cells of the ear's picture, as a left-right pair.
    `share` is (channels, steps), 0..1: how much of each cell's power to keep.  Each channel is turned up
    and down accordingly and passed through its filter once more, backward, which undoes the filter's delay;
    then the channels are added up again."""
    n = share.shape[1] * SPS
    g = ndi.uniform_filter1d(np.repeat(np.sqrt(share), SPS, axis=1), SPS, axis=1, mode="nearest")     # 5 ms fades
    y = np.zeros((2, n))
    for c, (b, a) in enumerate(_BANK):
        if share[c].any():
            y += signal.lfilter(b, a, (H.bands[:, c, :n] * g[c])[:, ::-1], axis=-1)[:, ::-1]
    return y / BANK_GAIN


def unit_share(H, k):
    """How much of each cell's power the extractor counts as unit k's: what is new in the unit's own cells,
    and, where a later unit has risen over it, what was there just before that unit rose."""
    u = H.units[k]
    P = H.P.mean(0) + 1e-12
    mine = np.where(u["old"] > FLOOR_DB, 10 ** ((u["old"] - 93.0) / 10), 0.0)        # older sound under this unit
    share = np.maximum(P - mine, 0) * u["clear"] / P
    for v in H.units[:k:-1]:                                                          # the earliest later unit decides
        under = u["mask"] & v["mask"]
        carried = np.minimum(np.where(v["old"] > FLOOR_DB, 10 ** ((v["old"] - 93.0) / 10), 0.0), P)
        share = np.where(under, np.maximum(carried - mine, 0) / P, share)
    return share


def emitted(H):
    """Everything the extractors emit for a recording: (unit number, tick, measurement) for every unit in
    every tick in which it has cells of its own."""
    out = []
    for k, u in enumerate(H.units):
        steps = np.nonzero(u["mask"].any(0))[0]
        for tick in range(steps[0] // STEPS_PER_TICK, min(steps[-1] // STEPS_PER_TICK + 1, H.E.shape[1] // STEPS_PER_TICK)):
            m = measure(H.bands, H.P, u, tick)
            if m:
                out.append((k, tick, m))
    return out


EMITTED = ("level", "center", "spread", "peak", "pitch", "harmonicity", "glide", "attack", "duration", "since_last",
           "flutter_rate", "flutter_depth", "direction", "time_difference", "level_difference", "agreement")
PLAIN = {"level": 62.0, "center": 1000.0, "spread": 0.4, "harmonicity": 1.0, "glide": 0.0, "attack": 5.0,
         "time_difference": 0.0, "level_difference": 0.0, "agreement": 1.0}


REBUILDS = {"all": EMITTED, "level": ("level",), "center": ("center",), "shape": ("center", "spread", "peak"), "startstop": ("attack",),
            "duration": ("duration",), "interval": ("since_last",), "pitch": ("pitch",), "harmonicity": ("pitch", "harmonicity"),
            "flutter": ("flutter_rate", "flutter_depth"), "glide": ("center", "glide"), "timediff": ("time_difference",),
            "leveldiff": ("level_difference",), "agreement": ("agreement",), "direction": ("direction",)}


def rebuild(recs, dur, keep=EMITTED, seed=0):
    """Sound made from nothing but emitted values.  Every unit becomes a band of noise, or a stack of
    overtones where it has a Pitch, that is shaped, timed and placed between the two channels by the values
    named in `keep`.  A value not in `keep` is replaced by the same plain setting for every unit, so what is
    heard is what the kept values carry.  Without since_last a unit starts at the beginning of its first
    tick; without duration it ends at the end of its last one."""
    n = int(round(dur * FS))
    t = np.arange(n) / FS
    rng = np.random.default_rng(seed)
    out = np.zeros((2, n))
    by_unit = {}
    for k, tick, m in recs:
        by_unit.setdefault(k, {})[tick] = m
    seg, hop = 400, 200                                    # 25 ms pieces, half overlapping
    f = np.fft.rfftfreq(seg, 1 / FS)
    lf = np.log2(np.maximum(f, 1.0))
    prev_start = None
    for k in sorted(by_unit):
        ticks = by_unit[k]
        first, last = min(ticks), max(ticks)

        def val(tick, name):
            m = ticks.get(tick)
            if m is None:
                return None
            v = m.get(name, m["channels"].get(name)) if name in keep else None
            return PLAIN.get(name) if v is None else v

        since = ticks[first]["channels"].get("since_last") if "since_last" in keep else None
        start = prev_start + since if (since is not None and prev_start is not None) else first * TICK
        prev_start = start if "since_last" in keep else None
        length = ticks[last]["channels"].get("duration") if "duration" in keep else None
        stop = start + length if length is not None else (last + 1) * TICK

        def shaped(tick, tau):
            """Spectrum shape and loudness of the unit at time tau."""
            cen = np.log2(val(tick, "center")) + val(tick, "glide") * (tau - (tick + 0.5) * TICK)
            env = np.exp(-0.5 * ((lf - cen) / max(val(tick, "spread"), 0.05)) ** 2)
            pk = val(tick, "peak")
            if pk:
                env = env + np.exp(-0.5 * ((lf - np.log2(pk)) / 0.06) ** 2)
            amp = 10 ** ((val(tick, "level") - 93.0) / 20) / np.sqrt(BANK_GAIN)
            rate, depth = val(tick, "flutter_rate"), val(tick, "flutter_depth")
            if rate and depth:
                amp = amp * (1 + depth * np.cos(2 * np.pi * rate * tau))
            return env / np.sqrt((env ** 2).mean() + 1e-12), amp

        def noise_part():
            _, _, Z = signal.stft(rng.standard_normal(n), FS, nperseg=seg, noverlap=seg - hop)
            for j in range(Z.shape[1]):
                tick = int(j * hop / FS / TICK)
                if tick in ticks:
                    env, amp = shaped(tick, j * hop / FS)
                    Z[:, j] *= env * amp
                else:
                    Z[:, j] = 0
            return signal.istft(Z, FS, nperseg=seg, noverlap=seg - hop)[1][:n]

        def tone_part():
            f0 = np.zeros(n)
            for tick in ticks:
                p = val(tick, "pitch")
                f0[int(round(tick * TICK * FS)):int(round((tick + 1) * TICK * FS))] = p or 0.0
            if not f0.any():
                return None, f0
            phase = 2 * np.pi * np.cumsum(f0) / FS
            y = np.zeros(n)
            for tick in ticks:
                p = val(tick, "pitch")
                if not p:
                    continue
                a, b = int(round(tick * TICK * FS)), min(int(round((tick + 1) * TICK * FS)), n)
                env, amp = shaped(tick, (tick + 0.5) * TICK)
                hs = np.arange(1, int(F_HI / p) + 1)
                w = np.interp(hs * p, f, env)
                part = (w[:, None] * np.sin(hs[:, None] * phase[None, a:b])).sum(0)
                y[a:b] = part / np.sqrt((part ** 2).mean() + 1e-12) * amp
            return y, f0

        common = noise_part()
        tone, f0 = tone_part()
        if tone is not None:                               # share of the sound that repeats
            h = np.zeros(n)
            for tick in ticks:
                h[int(round(tick * TICK * FS)):int(round((tick + 1) * TICK * FS))] = val(tick, "harmonicity") if val(tick, "pitch") else 0.0
            common = np.sqrt(h) * tone + np.sqrt(1 - h) * common
        gate = ((t >= start) & (t < stop)).astype(float)
        rise = np.clip((t - start) / (ticks[first]["channels"].get("attack", 5.0) / 1000 if "attack" in keep else 0.005), 0, 1)
        gate = ndi.uniform_filter1d(gate * rise, SPS, mode="constant")
        td = np.zeros(n)                                    # per tick: where between the two channels
        ld = np.zeros(n)
        ag = np.ones(n)
        for tick in ticks:
            a, b = int(round(tick * TICK * FS)), int(round((tick + 1) * TICK * FS))
            if "direction" in keep and "time_difference" not in keep:
                td[a:b] = np.sin(np.deg2rad(val(tick, "direction"))) * MIC_GAP / SOUND_SPEED * 1e6
            else:
                td[a:b] = val(tick, "time_difference")
            ld[a:b], ag[a:b] = val(tick, "level_difference"), val(tick, "agreement")
        sides = []
        for side in (-1, 1):                                # left, right
            x = common
            if ag.min() < 0.95:                             # the less the two sides agree, the more each gets noise of its own
                x = np.sqrt(ag) * common + np.sqrt(1 - ag) * noise_part()
            x = x * 10 ** (side * ld / 40)
            shift = -side * np.median(td[int(start * FS):int(min(stop, dur) * FS) or None]) / 2 * 1e-6
            sides.append(shift_samples(x * gate, shift + 0.001)[:n])
        out += np.stack(sides)
    return out


# ---------- more drawing ----------
PAL = ((30, 70, 200), (200, 30, 30), (20, 130, 40), (120, 120, 120), (160, 90, 200))


def bars(values, labels, name, title="", ylabel="", lo=0.0, hi=None, w=620, h=210, colors_=None, yfmt="{:.1f}"):
    hi = max(values) * 1.1 if hi is None else hi
    im, d, box = canvas(w, h, title)
    l, t, r, b = box
    n = len(values)
    for k, v in enumerate(values):
        x0 = l + (k + 0.2) * (r - l) / n
        x1 = l + (k + 0.8) * (r - l) / n
        y = b - (np.clip(v, lo, hi) - lo) / (hi - lo) * (b - t)
        d.rectangle([x0, y, x1, b], fill=(colors_[k] if colors_ else PAL[0]))
        d.text(((x0 + x1) / 2, y - 3), yfmt.format(v), fill="black", font=SMALL, anchor="mb")
    axes(d, box, "", ylabel, [((k + 0.5) / n, s) for k, s in enumerate(labels)], [(0, yfmt.format(lo)), (1, yfmt.format(hi))])
    im.save(os.path.join(OUT, name))


def topdown(true, found, name, title, head=0.0, w=620, h=300):
    """The robot seen from above, facing up the page.  Gray lines: where each source really is.
    Colored dots: the direction worked out from the two microphones."""
    im, d, _ = canvas(w, h, title)
    cx, cy, R = w / 2, h - 36, h - 80
    d.arc([cx - R, cy - R, cx + R, cy + R], 180, 360, fill=(190, 190, 190))
    d.polygon([(cx - 9, cy + 8), (cx + 9, cy + 8), (cx, cy - 14)], fill=(60, 60, 60))
    d.text((cx, cy + 12), "robot, facing up the page", fill="black", font=SMALL, anchor="ma")
    for k, (label, deg) in enumerate(true):
        a = np.deg2rad(deg - head)
        x, y = cx + R * np.sin(a), cy - R * np.cos(a)
        d.line([cx, cy, x, y], fill=(170, 170, 170))
        d.text((x + (8 if deg - head >= 0 else -8), y - 8), f"{label}: {deg - head:+.0f}", fill="black", font=SMALL,
               anchor="lm" if deg - head >= 0 else "rm")
    for k, (label, deg) in enumerate(found):
        a = np.deg2rad(deg)
        x, y = cx + 0.8 * R * np.sin(a), cy - 0.8 * R * np.cos(a)
        d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=PAL[k % len(PAL)])
        d.text((x, y + 9), f"{deg:+.0f}", fill=PAL[k % len(PAL)], font=SMALL, anchor="ma")
    im.save(os.path.join(OUT, name))


# ---------- records for the page ----------
FLOOR = {"level": 0.3, "center": 8.0, "spread": 0.04, "peak": 10.0, "agreement": 0.03, "since_last": 0.02, "harmonicity": 0.04, "pitch": 2.0, "glide": 0.5,
         "time_difference": 15.0, "level_difference": 0.4, "flutter_rate": 0.5, "flutter_depth": 0.05, "direction": 1.5}
START = {"hum": 0.115, "knock1": 0.305, "knock2": 0.7, "whistle": 0.79, "knock3": 1.105, "hiss": 1.2, "knock4": 1.505}


LOCUS = ("direction", "time_difference", "level_difference", "agreement")


def cand(meas, tick, keys):
    """One unit in one tick, in the platform's candidate shape.  Where the unit is from the robot goes in
    `locus`; the features of the sound go in `channels`.  Nothing in it names a Concept."""
    ch = meas["channels"]
    locus = {"direction": meas["direction"], "time_difference": ch["time_difference"],
             "level_difference": ch["level_difference"], "agreement": meas["agreement"]}
    return {"tick": tick, "lane": "hearing", "feature_kind": "sound", "locus": locus,
            "channels": {k: ch[k] for k in keys if k in ch and k not in LOCUS},
            "cell_count": meas["cell_count"], "salience": 0.0, "onset": meas["onset"], "offset": meas["offset"]}


def deltas(before, after, keys):
    out = []
    for k in keys:
        d = after[k] - before[k]
        if abs(d) >= FLOOR[k]:
            out.append({"type": k.upper(), "value": round(float(d), 2)})
    return out


def group(before, after, keys):
    """One group's before and after readings and its Transform."""
    keys = [k for k in keys if k in before and k in after]
    return {"before": {k: before[k] for k in keys}, "after": {k: after[k] for k in keys},
            "transform": {"deltas": deltas(before, after, keys)}}


def trailing_edges(E, ahead=8):
    """Cells after which a channel's level drops quickly: the end of something."""
    S = ndi.uniform_filter(E, (3, 3), mode="nearest")
    after = np.full_like(S, 1e9)
    for k in range(1, ahead + 1):
        after[:, :-k] = np.minimum(after[:, :-k], S[:, k:])
    after[:, -1] = S[:, -1]
    strong = S >= ndi.maximum_filter(S, (17, 1)) - SKIRT_DB
    return (S - after >= RISE_DB) & (S > FLOOR_DB) & strong


def glide_map(P, delay=7):
    """For each cell, did its sound arrive from the channel below (up, positive) or the channel above
    (down, negative) `delay` steps ago?"""
    A = np.sqrt(P.mean(0))
    past = np.zeros_like(A)
    past[:, delay:] = A[:, :-delay]
    below, above = np.zeros_like(A), np.zeros_like(A)
    below[1:], above[:-1] = past[:-1], past[1:]
    return np.minimum(A, below) - np.minimum(A, above)


def unit_level_track(H, u):
    lev = db(new_power(H.P.mean(0), u, u["clear"]).sum(0)) + 93.0
    return np.where(u["clear"].any(0), lev, np.nan)


def main():
    EX, DX = {}, {}
    H = Heard(scene())
    lr = H.lr
    write_wav("scene.wav", lr)
    for name in SOURCES:
        write_wav(f"scene-{name}.wav", scene(only=[name]))

    # the scene and its units
    curves([lr[0], lr[1]], "audio-scene-wave.png", DUR, "Pressure at the two microphones", labels=("left", "right"), yfmt="{:.2f}")
    heat(H.E, "audio-scene.png", DUR, "The sound scene after the simulated ear has split it into 40 channels", lo=20, hi=80)
    heat(leading_edges(H.E)[0].astype(float), "audio-edges.png", DUR, "Leading edges: where a channel's level rose quickly", lo=0, hi=1)
    heat(trailing_edges(H.E).astype(float), "audio-trailing.png", DUR, "Trailing edges: where a channel's level fell quickly", lo=0, hi=1)
    paint_units(H.E, H.units, "audio-units.png", "Units: each color is one sound that started together")
    EX["scene"] = {"units": len(H.units), "true": {k: dict(direction=v[0], distance=v[1], **true_cues(*v)) for k, v in SOURCES.items()},
                   "unit_starts_s": [round(u["start"] * STEP_MS / 1000, 3) for u in H.units],
                   "unit_channels": [int(u["mask"].any(1).sum()) for u in H.units]}

    hum, hiss, whistle8, whistle9 = H.feats(START["hum"], 12), H.feats(START["hiss"], 17), H.feats(START["whistle"], 8), H.feats(START["whistle"], 9)
    k1 = H.feats(START["knock1"], 3)
    hiss12, whistle10 = H.feats(START["hiss"], 12), H.feats(START["whistle"], 10)
    BASE = ("level", "center", "spread")
    EX["unit"] = cand(hum, 12, BASE)
    EX["frequency"] = {"hum": {"channels": {k: hum["channels"][k] for k in ("center", "spread")}},
                       "hiss": {"channels": {k: hiss["channels"][k] for k in ("center", "spread")}},
                       "whistle": {"channels": {k: whistle8["channels"][k] for k in ("center", "spread")}}}
    EX["level"] = {"hum": hum["channels"]["level"], "knock": k1["channels"]["level"], "hiss": hiss["channels"]["level"],
                   "whistle": whistle8["channels"]["level"]}
    EX["onset"] = {"knock": cand(k1, 3, ("level", "attack", "duration")), "hiss": cand(hiss12, 12, ("level", "attack")),
                   "whistle_end": cand(whistle10, 10, ("level", "duration"))}
    EX["pitch"] = {"hum": {k: hum["channels"].get(k) for k in ("pitch", "harmonicity")},
                   "hiss": {k: hiss["channels"].get(k) for k in ("pitch", "harmonicity")},
                   "knock": {k: k1["channels"].get(k) for k in ("pitch", "harmonicity")},
                   "whistle": {k: whistle8["channels"].get(k) for k in ("pitch", "harmonicity")}}
    EX["flutter"] = {k: hiss["channels"].get(k) for k in ("flutter_rate", "flutter_depth")}
    EX["glide"] = {"whistle8": {k: whistle8["channels"][k] for k in ("center", "glide")},
                   "whistle9": {k: whistle9["channels"][k] for k in ("center", "glide")}, "hum": hum["channels"]["glide"]}
    EX["ears"] = {n: {"time_difference": m["channels"]["time_difference"], "level_difference": m["channels"]["level_difference"],
                      "direction": m["direction"]} for n, m in (("hum", hum), ("knock", k1), ("whistle", whistle8), ("hiss", hiss))}
    EX["all_hum"] = cand(hum, 12, list(hum["channels"]))
    EX["all_hiss"] = cand(hiss, 17, list(hiss["channels"]))

    # what was extracted, turned back into sound: each unit's part of the recording, and sound made from
    # nothing but the emitted values (all of them, and one extractor's at a time)
    for k in range(len(H.units)):
        write_wav(f"cut-unit-{k + 1}.wav", cut_out(H, unit_share(H, k)))
    recs = emitted(H)
    for name, keep in REBUILDS.items():
        write_wav(f"rebuilt-{name}.wav", rebuild(recs, DUR, keep))
    back = Heard(rebuild(recs, DUR)).feats(START["hum"], 12)
    EX["round_trip"] = {"emitted": {k: hum["channels"].get(k) for k in ("level", "center", "spread", "pitch", "harmonicity", "time_difference", "level_difference")},
                        "heard_again": {k: back["channels"].get(k) for k in ("level", "center", "spread", "pitch", "harmonicity", "time_difference", "level_difference")},
                        "records": len(recs)}

    # how long each unit lasted
    names = ["hum", "knock 1", "knock 2", "whistle", "knock 3", "hiss", "knock 4"]
    lasted = []
    for n, u in zip(names, H.units):
        st = np.nonzero(u["mask"].any(0))[0]
        lasted.append((n, round(float((st[-1] - u["start"] + 1) * STEP_MS / 1000), 2), bool(st[-1] < H.E.shape[1] - 2)))
    ended = [x for x in lasted if x[2]]
    bars([x[1] for x in ended], [x[0] for x in ended], "audio-duration.png", "How long each sound lasted, for the five that ended",
         ylabel="seconds", lo=0, hi=0.3, yfmt="{:.2f}")
    EX["duration"] = [{"unit": n, "seconds": d, "ended": e} for n, d, e in lasted]

    # profiles: level in each channel
    prof = lambda HH, name, tick: np.maximum(db(HH.weights(START[name], tick)[0] / STEPS_PER_TICK) + 93.0, 20)
    curves([prof(H, "hum", 12), prof(H, "whistle", 8), prof(H, "hiss", 17)], "audio-profile.png", 1,
           "Level in each channel during one tick", xlabel="frequency, Hz", xticks=freq_ticks(), lo=20, hi=75,
           labels=("hum", "whistle", "hiss"), ylabel="level, dB")
    tracks = [unit_level_track(H, H.unit(START[n])) for n in ("hum", "whistle", "hiss")]
    kn = np.full(H.E.shape[1], np.nan)
    for n in ("knock1", "knock2", "knock3", "knock4"):
        t = unit_level_track(H, H.unit(START[n]))
        kn = np.where(np.isnan(t), kn, t)
    curves([np.nan_to_num(t, nan=20.0) for t in tracks + [kn]], "audio-level.png", DUR, "Level of each unit over time", lo=20, hi=80,
           labels=("hum", "whistle", "hiss", "knocks"), ylabel="level, dB")

    # events measured on the hum at tick 12
    def event(tick=12, name="hum", **kw):
        return Heard(scene(**kw)).feats(START[name], tick)
    closer, higher, dull, moved = event(where={"hum": (-40.0, 1.4)}), event(hum_f0=225.0), event(hum_tilt=2.0), event(where={"hum": (-20.0, 2.0)})
    c0 = hum["channels"]
    rel0 = {"direction": hum["direction"]}
    DX["closer"] = {"features": group(c0, closer["channels"], BASE), "level_only": group(c0, closer["channels"], ["level"]),
                    "relations": group(rel0, {"direction": closer["direction"]}, ["direction"])}
    DX["higher"] = {"features": group(c0, higher["channels"], ["level", "center", "pitch", "harmonicity"]),
                    "pitch_only": group(c0, higher["channels"], ["pitch"])}
    DX["dull"] = {"features": group(c0, dull["channels"], ["level", "center", "spread", "peak", "pitch"]),
                  "shape": group(c0, dull["channels"], ["center", "spread", "peak"])}
    DX["moved"] = {"features": group(c0, moved["channels"], ["level", "pitch", "time_difference", "level_difference"]),
                   "ears": group(c0, moved["channels"], ["time_difference", "level_difference"]),
                   "relations": group(rel0, {"direction": moved["direction"]}, ["direction"])}
    DX["same"] = {"features": group(c0, c0, ["level", "center", "pitch"]), "relations": group(c0, c0, ["time_difference", "level_difference"])}
    DX["glide"] = {"features": group(whistle8["channels"], whistle9["channels"], ["level", "center", "glide"]),
                   "center_only": group(whistle8["channels"], whistle9["channels"], ["center"])}
    DX["dull"]["spread_peak"] = group(c0, dull["channels"], ["spread", "peak"])
    DX["higher"]["peak_only"] = group(c0, higher["channels"], ["peak"])
    wh = H.weights(START["hum"], 12)[0]
    curves([np.maximum(db(wh / STEPS_PER_TICK) + 93.0, 20) - 45, sharpened(wh)], "audio-peaks.png", 1,
           "The hum, channel by channel", xlabel="frequency, Hz", xticks=freq_ticks(),
           lo=-15, hi=30, labels=("level, moved down 45 dB", "level with neighbors subtracted"), ylabel="dB", yfmt="{:+.0f}")
    curves([prof(H, "hum", 12), np.maximum(db(Heard(scene(hum_tilt=2.0)).weights(START["hum"], 12)[0] / STEPS_PER_TICK) + 93.0, 20)],
           "audio-profile-dull.png", 1, "The hum before and after it turns dull", xlabel="frequency, Hz", xticks=freq_ticks(),
           lo=20, hi=75, labels=("before", "dull"), ylabel="level, dB")
    write_wav("hum-higher.wav", scene(only=["hum"], hum_f0=225.0))
    write_wav("hum-dull.wav", scene(only=["hum"], hum_tilt=2.0))

    # the head turns 20 degrees to the right: every direction shifts by the same amount
    T = Heard(scene(head=20.0))
    th, ts = T.feats(START["hum"], 17), T.feats(START["hiss"], 17)
    h17 = H.feats(START["hum"], 17)
    DX["turn"] = {"hum": {"features": group(h17["channels"], th["channels"], ["level", "pitch"]),
                          "relations": group({"direction": h17["direction"]}, {"direction": th["direction"]}, ["direction"])},
                  "hiss": {"features": group(hiss["channels"], ts["channels"], ["level", "center"]),
                           "relations": group({"direction": hiss["direction"]}, {"direction": ts["direction"]}, ["direction"])}}
    DX["turn"]["hum"]["ears"] = group(h17["channels"], th["channels"], ["time_difference"])
    DX["turn"]["hiss"]["ears"] = group(hiss["channels"], ts["channels"], ["time_difference"])
    true = [(n, SOURCES[n][0]) for n in ("hum", "knocks", "whistle", "hiss")]
    found = [("hum", hum["direction"]), ("knocks", k1["direction"]), ("whistle", whistle8["direction"]), ("hiss", hiss["direction"])]
    topdown(true, found, "audio-direction-map.png", "Where the sounds are (gray) and where the two microphones place them (dots)")
    tk = T.feats(START["knock4"], 15)
    topdown([(n, SOURCES[n][0]) for n in ("hum", "knocks", "hiss")], [("hum", th["direction"]), ("knocks", tk["direction"]), ("hiss", ts["direction"])],
            "audio-turn-map.png", "After the head turns 20 degrees right: every sound has shifted 20 degrees left", head=20.0)
    EX["direction"] = {"found": dict(found), "true": dict(true),
                       "after_turn": {"hum": th["direction"], "knocks": tk["direction"], "hiss": ts["direction"]}}

    # agreement between the two microphones: a rushing sound from the right, in calm air and in wind.
    # Measured over the whole sound, because wind has no clean start and the start rule breaks it into pieces.
    rush = hear(mix(0.6, (0.05, 0.3 * ramp(noise(0.5, 200.0, 1200.0, seed=12), 20))), 30.0, 2.0)
    wind = np.stack([noise(0.6, 200.0, 1200.0, seed=31), noise(0.6, 200.0, 1200.0, seed=32)])
    wind *= np.sqrt(np.mean(rush ** 2) / np.mean(wind ** 2))
    write_wav("rush-calm.wav", rush)
    write_wav("rush-in-wind.wav", rush + wind)

    def whole(lr2):
        b, Pp = listen(lr2)
        return between_ears(b, Pp.mean(0)[:, 20:100].mean(1), int(0.1 * FS), int(0.5 * FS))
    ec, ew = whole(rush), whole(rush + wind)
    relc = {"time_difference": round(ec[0] / 5) * 5.0, "agreement": round(ec[4], 2)}
    relw = {"time_difference": round(ew[0] / 5) * 5.0, "agreement": round(ew[4], 2)}
    DX["wind"] = {"relations": group(relc, relw, ["time_difference", "agreement"])}
    EX["agreement"] = {"hum": hum["agreement"], "knock": k1["agreement"], "whistle": whistle8["agreement"], "hiss": hiss["agreement"],
                       "calm": relc, "wind": relw, "units_in_wind": len(Heard(np.pad(rush + wind, ((0, 0), (0, int(1.4 * FS))))).units)}
    xa = [((us - ec[3][0]) / (ec[3][-1] - ec[3][0]), str(us)) for us in (-400, -200, 0, 200, 400)]
    curves([ec[1], ew[1]], "audio-agreement.png", 1, "A rushing sound from the right: left against right at each shift", xticks=xa,
           xlabel="shift in microseconds", lo=-0.5, hi=1, yfmt="{:.1f}", labels=("calm", "in wind"), ylabel="agreement")

    # repetition: pitch and harmonicity
    def repeat(HH, name, tick):
        w, mm = HH.weights(START[name], tick)
        return periodicity(HH.bands, w, int(round(tick * TICK * FS)), int(round((tick + 1) * TICK * FS)), gate_of(mm, tick * STEPS_PER_TICK, (tick + 1) * STEPS_PER_TICK))
    _, _, tot_hum, rows_hum, lags = repeat(H, "hum", 12)
    _, _, tot_hiss, _, _ = repeat(H, "hiss", 17)
    keep = lags >= 0.00125
    xt = [((ms / 1000 - lags[keep][0]) / (lags[-1] - lags[keep][0]), str(ms)) for ms in (2, 4, 5, 8, 10, 12, 15)]
    heat(rows_hum[:, keep], "audio-repeat-hum.png", 1, "The hum: each channel compared with a delayed copy of itself", xticks=xt,
         xlabel="delay, ms", lo=-1, hi=1, paint=two_sided)
    curves([tot_hum[keep], tot_hiss[keep]], "audio-repeat-sum.png", 1, "Added up over channels", xticks=xt, xlabel="delay, ms",
           lo=-0.5, hi=1, yfmt="{:.1f}", labels=("hum", "hiss"), ylabel="agreement")
    off = Heard(scene(only=[]) + hear(mix(DUR, (0.1, 0.3 * ramp(harmonic(200.0, 1.9, jitter=0.25), 20))), -40.0, 2.0))
    om = off.feats(0.115, 12)
    w, mm = off.weights(0.115, 12)
    _, _, tot_off, _, _ = periodicity(off.bands, w, int(1.2 * FS), int(1.3 * FS), gate_of(mm, 240, 260))
    curves([tot_hum[keep], tot_off[keep]], "audio-inharmonic-sum.png", 1, "In tune, and with every overtone knocked off its place", xticks=xt,
           xlabel="delay, ms", lo=-0.5, hi=1, yfmt="{:.1f}", labels=("in tune", "out of tune"), ylabel="agreement")
    write_wav("hum-out-of-tune.wav", off.lr)
    DX["out_of_tune"] = {"features": group(c0, om["channels"], ["level", "harmonicity"])}
    EX["harmonicity"] = {"in_tune": c0["harmonicity"], "out_of_tune": om["channels"]["harmonicity"], "out_of_tune_pitch": om["channels"].get("pitch")}
    # two hums that start together: one unit by the leading-edge rule, two by repetition
    two = Heard(scene(only=[]) + hear(mix(DUR, (0.1, 0.3 * ramp(harmonic(200.0, 1.9), 20))), -40.0, 2.0)
                + hear(mix(DUR, (0.1, 0.3 * ramp(harmonic(270.0, 1.9), 20))), 30.0, 2.0))
    write_wav("two-hums.wav", two.lr)
    w, mm = two.weights(0.115, 12)
    _, _, tot_two, rows_two, _ = periodicity(two.bands, w, int(1.2 * FS), int(1.3 * FS), gate_of(mm, 240, 260))
    ia, ib = int(np.argmin(abs(lags - 1 / 200.0))), int(np.argmin(abs(lags - 1 / 270.0)))
    owner = np.where(w > 0.01 * w.max(), np.where(rows_two[:, ia] > rows_two[:, ib], 1, 2), 0)
    strip = np.repeat(np.where(owner[:, None] == 1, 0.9, np.where(owner[:, None] == 2, -0.9, 0.0)), 12, axis=1)
    heat(np.concatenate([rows_two[:, keep], strip], 1), "audio-two-hums.png", 1,
         "Two hums that start together, each channel compared with a delayed copy of itself",
         xticks=[(p * rows_two[:, keep].shape[1] / (rows_two[:, keep].shape[1] + 12), t) for p, t in xt], xlabel="delay, ms", lo=-1, hi=1, paint=two_sided)
    EX["two_hums"] = {"units_found": len(two.units), "channels_200": int((owner == 1).sum()), "channels_270": int((owner == 2).sum()),
                      "peaks": [round(float(tot_two[ia]), 2), round(float(tot_two[ib]), 2)]}

    # flutter
    F8 = Heard(scene(hiss_rate=6.0))
    f8 = F8.feats(START["hiss"], 17)
    DX["flutter"] = {"features": group(hiss["channels"], f8["channels"], ["level", "center", "flutter_rate", "flutter_depth"])}
    fa, fb = flutter(H.P, H.unit(START["hiss"]), 360), flutter(F8.P, F8.unit(START["hiss"]), 360)
    smooth = lambda a: ndi.uniform_filter1d(a / a.mean(), 7, mode="nearest")
    curves([smooth(fa[2]), smooth(fb[2])], "audio-flutter-track.png", 0.5, "Loudness of the hiss over half a second",
           lo=0.5, hi=1.5, yfmt="{:.1f}", labels=("4 swells a second", "6 swells a second"), ylabel="relative loudness")
    top = fa[4] <= 20
    curves([fa[3][top], fb[3][top]], "audio-flutter-spectrum.png", 1, "How strongly the loudness rises and falls at each rate",
           xticks=[(r / 20, str(r)) for r in (0, 4, 8, 12, 16, 20)], xlabel="swells per second", lo=0, hi=0.5, yfmt="{:.2f}",
           labels=("4 a second", "6 a second"), ylabel="depth")
    write_wav("hiss-faster.wav", scene(only=["hiss"], hiss_rate=6.0))

    # glide: one whistle up, one down
    ud = np.zeros((2, int(1.0 * FS))) + 0.001 * np.random.default_rng(5).standard_normal((2, int(1.0 * FS)))
    ud = ud + hear(mix(1.0, (0.1, 0.4 * ramp(sweep(1500, 3000, 0.25), 10)), (0.55, 0.4 * ramp(sweep(3000, 1500, 0.25), 10))), 0.0, 2.5)
    G = Heard(ud)
    write_wav("whistles-up-down.wav", ud)
    heat(G.E, "audio-glide.png", 1.0, "A whistle gliding up, then one gliding down", lo=20, hi=80)
    gm = glide_map(G.P)
    heat(gm, "audio-glide-map.png", 1.0, "Red: the sound came from the channel below. Blue: from the channel above", paint=two_sided,
         lo=0, hi=np.abs(gm).max() * 0.6)
    up, down = G.feats(0.105, 2), G.feats(0.555, 6)
    EX["glide"]["up"], EX["glide"]["down"] = up["channels"]["glide"], down["channels"]["glide"]

    # between the two microphones
    def ears(HH, name, tick):
        w, mm = HH.weights(START[name], tick)
        return between_ears(HH.bands, w, int(round(tick * TICK * FS)), int(round((tick + 1) * TICK * FS)), gate_of(mm, tick * STEPS_PER_TICK, (tick + 1) * STEPS_PER_TICK))
    sums = []
    for name, tick in (("hum", 12), ("knock1", 3), ("whistle", 8), ("hiss", 17)):
        td, total, rows, shifts, _ = ears(H, name, tick)
        sums.append(total / total.max())
        xs = [((us - shifts[0]) / (shifts[-1] - shifts[0]), str(us)) for us in (-400, -200, 0, 200, 400)]
        if name in ("hum", "knock1"):
            heat(rows, f"audio-ears-{name}.png", 1, f"The {name.rstrip('1')}: left and right compared in each channel, at each shift", xticks=xs,
                 xlabel="shift in microseconds (right of zero: the right microphone hears it first)", lo=-1, hi=1, paint=two_sided)
    curves(sums, "audio-ears-sum.png", 1, "Added up over channels", xticks=xs,
           xlabel="shift in microseconds (right of zero: the right microphone hears it first)", lo=-0.5, hi=1, yfmt="{:.1f}",
           labels=("hum", "knock", "whistle", "hiss"), ylabel="agreement")
    ld = []
    for name, tick in (("hum", 12), ("knock1", 3), ("hiss", 17)):
        u = H.unit(START[name])
        m = tick_cells(u, tick)
        l, r = new_power(H.P[0], u, m).sum(1), new_power(H.P[1], u, m).sum(1)
        ld.append(np.where(l + r > 0.01 * (l + r).max(), db(r) - db(l), 0.0))
    curves(ld, "audio-level-difference.png", 1, "Right minus left level in each channel", xlabel="frequency, Hz", xticks=freq_ticks(),
           lo=-15, hi=15, labels=("hum", "knock", "hiss"), ylabel="dB", yfmt="{:+.0f}")

    # something walking closer: four knocks, each nearer and further round to the front
    path = [(50.0, 4.0), (42.0, 3.2), (30.0, 2.4), (12.0, 1.6)]
    wl = 0.001 * np.random.default_rng(42).standard_normal((2, int(DUR * FS)))
    for k, (t0, (d, r)) in enumerate(zip(KNOCK_TIMES, path)):
        wl = wl + hear(mix(DUR, (t0, knock(seed=1))), d, r)
    Wk = Heard(wl)
    write_wav("walker.wav", wl)
    steps = [Wk.feats(t0 + 0.005 + r / SOUND_SPEED, int((t0 + r / SOUND_SPEED) / TICK)) for t0, (d, r) in zip(KNOCK_TIMES, path)]
    EX["approach"] = {"true": [{"direction": d, "distance": r} for d, r in path],
                      "found": [{"tick": int((t0 + r / SOUND_SPEED) / TICK), "level": m["channels"]["level"], "direction": m["direction"]}
                                for m, t0, (d, r) in zip(steps, KNOCK_TIMES, path)]}
    bars([m["channels"]["level"] for m in steps], [f"knock {k + 1}: {r} m" for k, (d, r) in enumerate(path)], "audio-approach-level.png",
         "Level of each footfall as the walker comes closer", ylabel="level, dB", lo=40, hi=75)
    topdown([(f"knock {k + 1}", d) for k, (d, r) in enumerate(path)], [(f"knock {k + 1}", m["direction"]) for k, m in enumerate(steps)],
            "audio-approach-map.png", "Direction of each footfall")
    EX["approach"]["records"] = [cand(m, int((t0 + r / SOUND_SPEED) / TICK), ("level", "center")) for m, t0, (d, r) in zip(steps, KNOCK_TIMES, path)]
    arrive = [round(u["start"] * STEP_MS / 1000, 3) for u in Wk.units]
    late = list(KNOCK_TIMES)
    late[2] += 0.1
    ul = 0.001 * np.random.default_rng(42).standard_normal((2, int(DUR * FS)))
    for t0, (d, r) in zip(late, path):
        ul = ul + hear(mix(DUR, (t0, knock(seed=1))), d, r)
    Wl = Heard(ul)
    write_wav("walker-uneven.wav", ul)
    arrive_l = [round(u["start"] * STEP_MS / 1000, 3) for u in Wl.units]
    gaps, gaps_l = [round(b - a, 2) for a, b in zip(arrive, arrive[1:])], [round(b - a, 2) for a, b in zip(arrive_l, arrive_l[1:])]
    EX["interval"] = {"even": gaps, "uneven": gaps_l, "units": [len(Wk.units), len(Wl.units)]}
    bars(gaps + gaps_l, [f"even {k + 2}" for k in range(len(gaps))] + [f"uneven {k + 2}" for k in range(len(gaps_l))], "audio-interval.png",
         "Time since the previous footfall, for an even walk and one with a late third step", ylabel="seconds", lo=0, hi=0.6,
         colors_=[PAL[0]] * len(gaps) + [PAL[1]] * len(gaps_l), yfmt="{:.2f}")
    DX["interval"] = {"features": group({"level": steps[1]["channels"]["level"], "since_last": gaps_l[0]},
                                        {"level": steps[2]["channels"]["level"], "since_last": gaps_l[1]}, ["since_last"])}
    EX["approach"]["time_difference"] = [m["channels"]["time_difference"] for m in steps]
    DX["approach"] = {"features": group(steps[1]["channels"], steps[2]["channels"], ["level"]),
                      "ears": group(steps[1]["channels"], steps[2]["channels"], ["time_difference"]),
                      "relations": group({"direction": steps[1]["direction"]}, {"direction": steps[2]["direction"]}, ["direction"])}

    # an echo: the same knock again 8 ms later from the other side
    one = mix(0.3, (0.05, knock(seed=1)))
    quiet = 0.001 * np.random.default_rng(3).standard_normal((2, int(0.3 * FS)))
    plain = quiet + hear(one, 30.0, 3.0)
    echo = plain + 0.7 * hear(mix(0.3, (0.058, knock(seed=1))), -50.0, 3.0)
    write_wav("knock-with-echo.wav", echo)
    t_on = int((0.05 + 3.0 / SOUND_SPEED) * FS)

    def shift_over_time(lr2):
        b, Pp = listen(lr2)
        w = Pp.mean(0)[:, t_on // 80:t_on // 80 + 8].mean(1)
        return [between_ears(b, w, t_on + k * 32, t_on + k * 32 + 96)[0] for k in range(12)]
    a_plain, a_echo = shift_over_time(plain), shift_over_time(echo)
    curves([a_plain, a_echo], "audio-echo.png", 0.024, "Best shift in successive 6 ms windows", lo=-450, hi=450,
           xticks=[(ms / 24, str(ms)) for ms in (0, 4, 8, 12, 16, 20, 24)], xlabel="time since the knock began, ms",
           labels=("knock alone", "knock with echo"), ylabel="shift, microseconds", yfmt="{:+.0f}")
    be, Pe = listen(echo)
    we = Pe.mean(0)[:, t_on // 80:t_on // 80 + 8].mean(1)
    first, whole = between_ears(be, we, t_on, t_on + 96)[0], between_ears(be, we, t_on, t_on + 640)[0]
    late = between_ears(be, we, t_on + 224, t_on + 384)[0]
    EX["echo"] = {"true_direction": 30.0, "echo_direction": -50.0, "echo_delay_ms": 8.0, "echo_true": true_cues(-50.0, 3.0),
                  "from_14_ms_on": {"time_difference": round(late), "direction": round(direction_from(late), 1)},
                  "first_6_ms": {"time_difference": round(first), "direction": round(direction_from(first), 1)},
                  "whole_40_ms": {"time_difference": round(whole), "direction": round(direction_from(whole), 1)},
                  "windows_plain": [round(v) for v in a_plain], "windows_echo": [round(v) for v in a_echo]}

    # rarity: the same knock again and again, then a different one
    seq = [knock(seed=1)] * 5 + [knock(lo=2500.0, hi=6000.0, seed=2)] + [knock(seed=1)] * 2
    rl = 0.001 * np.random.default_rng(8).standard_normal((2, int(2.2 * FS)))
    rl = rl + hear(mix(2.2, *[(0.1 + 0.25 * k, x) for k, x in enumerate(seq)]), 30.0, 3.0)
    write_wav("knocks-with-odd-one.wav", rl)
    Pr = listen(rl)[1].mean(0)
    tired, resp = np.zeros(N_CH), []
    for k in range(len(seq)):
        s0 = int((0.1 + 0.25 * k + 3.0 / SOUND_SPEED) * 1000 / STEP_MS)
        drive = np.sqrt(Pr[:, s0:s0 + 12].mean(1))
        resp.append(float((drive * (1 - tired)).sum() / drive.sum()))        # share of its full, rested response
        tired = (tired + (1 - tired) * 0.6 * drive / drive.max()) * np.exp(-0.25 / 1.5)     # tires with use, recovers in 1.5 s
    resp = [round(r, 2) for r in resp]
    bars(resp, [f"{k + 1}" if k != 5 else "6 (odd)" for k in range(len(seq))], "audio-rarity.png",
         "Share of its full response that each knock gets when channels tire with use", ylabel="response", lo=0, hi=1.2,
         colors_=[PAL[0]] * 5 + [PAL[1]] + [PAL[0]] * 2, yfmt="{:.2f}")
    EX["rarity"] = {"response": resp, "salience": [round(r, 2) for r in resp]}

    # the robot's own footfalls
    cmds = (0.2, 0.6, 1.0, 1.4, 1.8)
    thud = lambda k: knock(dur=0.08, lo=80.0, hi=700.0, seed=20 + k)
    own = mix(DUR, *[(t + 0.02, 0.25 * thud(k)) for k, t in enumerate(cmds)])
    ol = scene(only=["hum", "knocks"]) + np.stack([own, own])
    write_wav("own-footfalls.wav", ol)
    O = Heard(ol)
    marks = [(t, (255, 255, 255)) for t in cmds]
    mine, rows = [], []
    for u in O.units:
        t0 = u["start"] * STEP_MS / 1000
        tick = int(t0 / TICK)
        m = measure(O.bands, O.P, u, tick) or measure(O.bands, O.P, u, tick + 1)
        after = [t for t in cmds if 0 <= t0 - t <= 0.06]
        is_mine = bool(after)
        mine.append(is_mine)
        rows.append({"start_s": round(t0, 3), "after_step_command_ms": round((t0 - after[0]) * 1000) if after else None,
                     "time_difference": m["channels"]["time_difference"], "level_difference": m["channels"]["level_difference"],
                     "center": m["channels"]["center"], "own": is_mine})

    def paint_marked(us, name, title):
        g = np.clip((O.E - 20) / 60, 0, 1)[..., None] * np.array([150.0, 150, 150]) + 40
        pal = [(60, 120, 230), (240, 150, 40), (40, 170, 90), (220, 60, 60), (160, 90, 200), (0, 170, 180), (230, 200, 40), (240, 110, 170)]
        for k, u in us:
            g[u["mask"]] = 0.35 * g[u["mask"]] + 0.65 * np.array(pal[k % len(pal)])
        heat(g / 255, name, DUR, title, paint=lambda v: v * 255, lo=0, hi=1, lines=marks)
    paint_marked(list(enumerate(O.units)), "audio-own.png", "A hum, a walker's knocks and the robot's own footfalls")
    paint_marked([(k, u) for k, u in enumerate(O.units) if not mine[k]], "audio-own-left.png", "The units left when those that follow a step command are set aside")
    first_own = next(k for k, v in enumerate(mine) if v)
    fo = O.units[first_own]
    fm = measure(O.bands, O.P, fo, int(fo["start"] * STEP_MS / 1000 / TICK))
    EX["own"] = {"units": rows, "own_count": int(sum(mine)), "record": cand(fm, int(fo["start"] * STEP_MS / 1000 / TICK), ("level", "center", "time_difference", "level_difference", "attack"))}

    # the smallest check that fails if unit finding, pitch or the two-microphone comparison break
    assert EX["scene"]["units"] == 7 and abs(EX["pitch"]["hum"]["pitch"] - 200) <= 2, "units or pitch are off"
    assert abs(EX["ears"]["hum"]["time_difference"] - EX["scene"]["true"]["hum"]["time_difference_us"]) <= 15, "time difference is off"
    assert own["own_count"] == len(cmds) if (own := EX["own"]) else False, "own footfalls are off"
    rt = EX["round_trip"]
    assert abs(rt["heard_again"]["pitch"] - rt["emitted"]["pitch"]) <= 2 and abs(rt["heard_again"]["level"] - rt["emitted"]["level"]) <= 3, "rebuilt sound does not measure like the original"

    EX["deltas"] = DX
    EX["settings"] = {"sample_rate": FS, "microphone_gap_m": MIC_GAP, "microphone_aim_deg": MIC_AIM, "tick_s": TICK, "channels": N_CH,
                      "lowest_hz": F_LO, "highest_hz": F_HI, "step_ms": STEP_MS, "rise_db": RISE_DB, "floor_db": FLOOR_DB}
    json.dump(EX, open(os.path.join(HERE, "audio-examples.json"), "w"), indent=1)
    return EX


if __name__ == "__main__":
    EX = main()
    print(json.dumps({k: v for k, v in EX.items() if k != "deltas"}, indent=None)[:6000])
    for k, v in EX["deltas"].items():
        print(k, json.dumps(v))
