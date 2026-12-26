"""A check: the total of audible differences of several clips, side by side, for the twelve studied sounds and
for the eight never studied (for those: this one total per sound and clip, and nothing else).

Run from the page folder:
  python3 sound-trials/scores_of_every_clip_side_by_side.py <clip number> [<clip number> ...]
The first clip named is the one the others are held against: a total that moved by more than 0.15 is marked.
"""
import sys
from multiprocessing import Pool

sys.path.insert(0, "sound-trials")
import sounds_never_studied as S

D = S.D


def total(job):
    sound, s, _ = D.one(job)
    return None if s is None else sum(s[k] for k in D.KINDS)


if __name__ == "__main__":
    clips = sys.argv[1:]
    for title, names in (("studied", D.SOUNDS[:12]), ("never studied", S.NAMES)):
        with Pool(8) as pool:
            got = pool.map(total, [(n, c) for n in names for c in clips])
        rows = [got[i * len(clips):(i + 1) * len(clips)] for i in range(len(names))]
        print("\n%-34s %s" % (title, "".join("%14s" % ("clip " + c) for c in clips)))
        for n, r in zip(names, rows):
            cells = ["%14s" % "-" if v is None else "%10.2f%4s" % (v, "" if k == 0 or r[0] is None or abs(v - r[0]) <= 0.15 else (" up" if v > r[0] else " dn"))
                     for k, v in enumerate(r)]
            print("%-34s %s" % (n, "".join(cells)))
        sums = [sum(r[k] for r in rows if r[k] is not None) for k in range(len(clips))]
        print("%-34s %s" % ("all together", "".join("%10.2f    " % v for v in sums)))
