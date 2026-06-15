"""Convenience: run the practice simulator on a single question via the binary.
  python harness/run_one.py "Mua 2 iPhone dung ma WINNER ship Ha Noi?"
Finds the practice binary under bin/practice/. (You can also just run the binary.)"""
from __future__ import annotations
import json
import glob
import subprocess
import sys
import tempfile
import os

def main():
    q = sys.argv[1] if len(sys.argv) > 1 else "Mua 2 iPhone dung ma WINNER, ship Ha Noi - tong bao nhieu?"
    suffix = ".exe" if sys.platform == "win32" else ""
    bins = glob.glob(f"bin/practice/observathon-sim*{suffix}") or glob.glob(f"observathon-sim*{suffix}")
    # filter out non-executables if any
    bins = [b for b in bins if not b.endswith(".py") and not os.path.isdir(b)]
    if not bins:
        print(f"No practice binary matching observathon-sim*{suffix} found."); sys.exit(1)
    qf = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False)
    json.dump([{"qid": "one", "question": q, "spec": {}, "session": "one", "turn": 0}], qf); qf.close()
    out = tempfile.mktemp(suffix=".json")
    subprocess.run([bins[0], "--practice", "--config", "solution/config.json",
                    "--wrapper", "solution/wrapper.py", "--questions", qf.name, "--out", out], check=False)
    if os.path.exists(out):
        print(json.dumps(json.load(open(out))["results"][0], ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
