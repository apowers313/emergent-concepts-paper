"""A machine listener for clips of speech: a speech recognizer writes down what it hears and the words are
compared with the sentence that was spoken.  It stands in for a person only roughly: it was trained on ordinary
recordings, so it is a stricter judge of unusual sound than a practiced human listener.

    uv run --with faster-whisper python3 machine_listener.py <manifest.json> <out.json> [model]

The manifest is a list of {"wav": path, "text": the sentence spoken, ...}; the other keys are passed through.
"""
import json
import re
import sys
import wave

import numpy as np
from faster_whisper import WhisperModel


def read(path):
    """A 16 kHz, 16-bit wav as one track of floats (two channels are averaged)."""
    with wave.open(path) as f:
        assert f.getframerate() == 16000 and f.getsampwidth() == 2, path
        x = np.frombuffer(f.readframes(f.getnframes()), "<i2").reshape(-1, f.getnchannels())
    return (x.mean(1) / 32768).astype(np.float32)

NUMBERS = {"twentieth": "20th"}


def words(s):
    s = s.lower().replace("etc.", "etcetera").replace("&", "and")
    return [NUMBERS.get(w, w) for w in re.sub(r"[^a-z0-9' ]", " ", s).split()]


def hits(ref, hyp):
    """Words of `ref` found in `hyp` in order (longest common subsequence)."""
    L = [[0] * (len(hyp) + 1) for _ in range(len(ref) + 1)]
    for i, a in enumerate(ref):
        for j, b in enumerate(hyp):
            L[i + 1][j + 1] = L[i][j] + 1 if a == b else max(L[i][j + 1], L[i + 1][j])
    return L[-1][-1]


def main():
    manifest, out = sys.argv[1], sys.argv[2]
    model = WhisperModel(sys.argv[3] if len(sys.argv) > 3 else "small.en", device="cpu", compute_type="int8", cpu_threads=16)
    rows = json.load(open(manifest))
    heard = {}                          # a clip listed twice is listened to once
    for k, r in enumerate(rows):
        if r["wav"] not in heard:
            segs, _ = model.transcribe(read(r["wav"]), language="en", beam_size=5, temperature=0.0, condition_on_previous_text=False)
            heard[r["wav"]] = " ".join(s.text.strip() for s in segs)
        r["heard"] = heard[r["wav"]]
        ref, hyp = words(r["text"]), words(r["heard"])
        r["words"], r["right"] = len(ref), hits(ref, hyp)
        if k % 20 == 0:
            print(k, len(rows), r["wav"].split("/")[-1], "|", r["heard"], flush=True)
    json.dump(rows, open(out, "w"), indent=1)


if __name__ == "__main__":
    assert hits(words("the two men shook hands"), words("The two men, uh, shook hands.")) == 5
    assert hits(words("a b c"), words("x y")) == 0
    main()
