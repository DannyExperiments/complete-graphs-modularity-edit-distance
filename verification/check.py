"""Run both exact distance computations and compare each with its frozen output."""
from pathlib import Path
import subprocess
import sys


def main():
    here = Path(__file__).resolve().parent
    cases = (("replay.py", "packet-replay.txt"), ("independent.py", "independent-replay.txt"))
    for script, expected in cases:
        run = subprocess.run([sys.executable, "-I", str(here / script)], check=True,
                             stdout=subprocess.PIPE, text=True)
        if run.stdout != (here / "results" / expected).read_text(encoding="utf-8"):
            raise SystemExit(f"Output differs from the checked census: {script}")
        print(run.stdout, end="")
    print("Both exact distance computations passed for all 33,856 labelled graphs.")


if __name__ == "__main__":
    main()
