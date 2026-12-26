"""A real place as the extractors hear it from the moment the ear is switched on, kept on disk so that a check
or a trial does not have to run the ear again.  heard(key) returns (recording with 0.2 s of silence in front,
what the ear heard with its sources, every source read 20 ms at a time).  Import from the page folder.
"""
import os
import pickle
import sys

import numpy as np

sys.path.insert(0, ".")
import audio_events as A
import make_audio_examples as M
import make_audio_tests as T

FS = 16000
LEAD = 0.2
KEEP = os.path.join("..", "..", "..", "tmp", "heard-from-switch-on")      # 1.4 GB, in the folder git ignores; these scripts run from the page folder
PLACES = {"birds": "forest-with-birds", "rain": "rain-on-a-roof", "workshop": "workshop", "hallway": "stairwell",
          "kitchen": "kitchen-dishes", "street": "city-street"}


def heard(key):
    M.TD_SPAN_US = 800.0                               # the spacing of the microphones of a real recording is unknown
    path = os.path.join(KEEP, key + ".pickle")
    if os.path.exists(path):
        return pickle.load(open(path, "rb"))
    lr, _ = T.read_wav(os.path.join(M.SND, "real-%s.wav" % key))
    lr = lr * 10 ** ((70.0 - np.percentile(M.picture(M.listen(lr)[1]), 95)) / 20)       # a microphone gain, as on the page
    lr = np.concatenate([0.001 * np.random.default_rng(42).standard_normal((2, int(LEAD * FS))), lr], 1)
    H = A.hear(lr)
    S = A.follow(H)
    os.makedirs(KEEP, exist_ok=True)
    pickle.dump((lr, H, S), open(path, "wb"), protocol=4)
    return lr, H, S


if __name__ == "__main__":
    from multiprocessing import Pool
    with Pool(6) as pool:
        for key, (lr, H, S) in zip(PLACES, pool.map(heard, PLACES, chunksize=1)):
            print(key, lr.shape, len(S), "sources")
