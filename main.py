"""Sick-day excuse mover. Straight path in, straight path out."""

import json
import os
import pathlib
import sys

ROOF = 200  # anything past this bounces at the sealed scorer


def guarded_run() -> dict:
    try:
        home = pathlib.Path(__file__).resolve().parent
        excuse = (home / "entry.txt").read_text(encoding="utf-8").strip()
        n = len(excuse)
        if not 1 <= n <= ROOF:
            return {"ok": False, "chars": n}
        landing = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
        landing.mkdir(parents=True, exist_ok=True)
        (landing / "entry.txt").write_text(excuse, encoding="utf-8")
        return {"ok": True, "chars": n}
    except OSError as problem:
        return {"ok": False, "error": str(problem)[:120]}


if __name__ == "__main__":
    print(json.dumps(guarded_run()))
    sys.exit(0)
