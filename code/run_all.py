from __future__ import annotations

import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PYTHON = sys.executable


def run(script: str) -> None:
    print(f"Running {script}")
    subprocess.run([PYTHON, str(ROOT / "code" / script)], check=True)


def main() -> None:
    run("01_inventory_data.py")
    run("02_reproduce_released_results.py")
    run("03_build_execution_log.py")


if __name__ == "__main__":
    main()
