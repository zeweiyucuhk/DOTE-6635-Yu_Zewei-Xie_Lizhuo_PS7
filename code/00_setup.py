from __future__ import annotations

import csv
import json
import math
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA_RAW = ROOT / "data" / "raw"
DATA_PROCESSED = ROOT / "data" / "processed"
DATA_SAMPLES = ROOT / "data" / "samples"
RESULTS_TABLES = ROOT / "results" / "tables"
RESULTS_LOGS = ROOT / "results" / "logs"
NOTES = ROOT / "notes"

RELEASED_RESULT_FILES = {
    "NL4OPT": DATA_RAW / "released_results" / "NL4OPT.executed.jsonl",
    "MAMO EasyLP": DATA_RAW / "released_results" / "MAMO_EasyLP.executed.jsonl",
    "MAMO ComplexLP": DATA_RAW / "released_results" / "MAMO_ComplexLP.executed.jsonl",
    "IndustryOR": DATA_RAW / "released_results" / "IndustryOR.executed.jsonl",
}

PAPER_REPORTED_ACCURACY = {
    "NL4OPT": 0.857,
    "MAMO EasyLP": 0.823,
    "MAMO ComplexLP": 0.374,
    "IndustryOR": 0.380,
    "Micro Avg": 0.714,
    "Macro Avg": 0.608,
}

NUMERICAL_ERR_TOLERANCE = 0.05


def ensure_dirs() -> None:
    for path in [DATA_PROCESSED, DATA_SAMPLES, RESULTS_TABLES, RESULTS_LOGS, NOTES]:
        path.mkdir(parents=True, exist_ok=True)


def read_jsonl(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def write_jsonl(path: Path, rows: list[dict]) -> None:
    with path.open("w", encoding="utf-8") as fh:
        for row in rows:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")


def write_csv(path: Path, rows: list[dict], fieldnames: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def is_match(gt_answer, pred_answer, tolerance: float = NUMERICAL_ERR_TOLERANCE) -> bool:
    if gt_answer == "No Best Solution":
        return pred_answer == gt_answer
    if pred_answer is None or pred_answer == "No Best Solution":
        return False
    try:
        gt = round(float(gt_answer))
        pred = round(float(pred_answer))
    except (TypeError, ValueError, OverflowError):
        return False
    if gt == 0:
        return abs(pred) <= tolerance
    return math.isfinite(pred) and abs((pred - gt) / gt) <= tolerance


def score_rows(rows: list[dict]) -> dict:
    correct = 0
    failures = 0
    examples = []
    for index, row in enumerate(rows, start=1):
        ok = is_match(row.get("en_answer"), row.get("execution_best_solution"))
        correct += int(ok)
        if not ok:
            failures += 1
            examples.append(
                {
                    "index": index,
                    "ground_truth": row.get("en_answer"),
                    "prediction": row.get("execution_best_solution"),
                    "execution_state": row.get("execution_state"),
                    "question": (row.get("en_question") or "")[:240],
                }
            )
    total = len(rows)
    return {
        "n": total,
        "correct": correct,
        "incorrect": failures,
        "accuracy": correct / total if total else float("nan"),
        "error_examples": examples,
    }


def pct(x: float) -> str:
    return f"{100 * x:.1f}%"
