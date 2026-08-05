"""REM-5(b) diagnosis: cProfile an objectworld b-flat run (wave-1
config) to find the base-scan regression. Profile artifact + pstats
text dumped next to the run dir. ASCII only."""

import cProfile
import os
import pstats
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)  # abstraction-experiment/
sys.path.insert(0, ROOT)

os.environ["PYTHONHASHSEED"] = "0"

from src import harness  # noqa: E402

RUN_ID = "rem5-profile-ow-bflat-t2000-s1"
ARGS = ["--gym", "objectworld", "--ticks", "2000", "--seed", "1",
        "--config", "b-flat", "--run-id", RUN_ID,
        "--runs-dir", os.path.join(ROOT, "runs")]

prof_path = os.path.join(ROOT, "runs", RUN_ID + ".prof")
txt_path = os.path.join(ROOT, "runs", RUN_ID + "-pstats.txt")

profiler = cProfile.Profile()
profiler.enable()
try:
    harness.main(ARGS)
finally:
    profiler.disable()
    profiler.dump_stats(prof_path)
    with open(txt_path, "w") as f:
        st = pstats.Stats(profiler, stream=f)
        st.sort_stats("cumulative").print_stats(60)
        st.sort_stats("tottime").print_stats(60)
    print("profile written:", prof_path, txt_path)
