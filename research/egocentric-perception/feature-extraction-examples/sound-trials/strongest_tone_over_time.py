"""A check: the strongest tone of a recording over time, read from the recording itself and not by the extractors.
Every 5 ms, from the 16 ms around it: the frequency of the strongest line between f0 and f1, and how far it stands
above the middle level of that range.  One printed row per 50 ms.

Run from the page folder:  python3 sound-trials/strongest_tone_over_time.py <key> <t0> <t1> <f0> <f1>
<key> is a real place heard from switch-on: birds rain workshop hallway kitchen street.  Times count from the
start of the recording, without the 0.2 s of silence in front.
"""
import sys

import numpy as np

sys.path.insert(0, ".")
sys.path.insert(0, "sound-trials")
from heard_from_switch_on import FS, LEAD, heard

WIN, HOP, NFFT = 256, 80, 2048


def ridge(x, f0, f1):
    """(time of each step, frequency of the strongest line, dB above the middle level of the range)."""
    f = np.fft.rfftfreq(NFFT, 1 / FS)
    keep = (f >= f0) & (f <= f1)
    n = (len(x) - WIN) // HOP
    out = np.zeros((n, 3))
    for i in range(n):
        P = np.abs(np.fft.rfft(x[i * HOP:i * HOP + WIN] * np.hanning(WIN), NFFT)) ** 2
        k = int(np.argmax(P * keep))
        out[i] = (i * HOP + WIN / 2) / FS, f[k], 10 * np.log10(P[k] / (np.median(P[keep]) + 1e-30))
    return out


if __name__ == "__main__":
    key, t0, t1, f0, f1 = sys.argv[1], *map(float, sys.argv[2:6])
    lr = heard(key)[0][:, int(LEAD * FS):]
    r = ridge(lr.mean(0)[int(t0 * FS):int(t1 * FS)], f0, f1)
    for i in range(0, len(r) - 9, 10):
        print("%6.2f s  %s" % (t0 + r[i, 0], " ".join("%5d" % v if d >= 15 else "    ." for _, v, d in r[i:i + 10])))
