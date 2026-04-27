from __future__ import annotations

import json
import subprocess
from collections import Counter
from pathlib import Path

from importlib.machinery import SourceFileLoader


setup = SourceFileLoader("setup", str(Path(__file__).with_name("00_setup.py"))).load_module()


def first_keys(rows: list[dict]) -> str:
    return ", ".join(rows[0].keys()) if rows else ""


def count_field(rows: list[dict], field: str) -> dict[str, int]:
    return dict(Counter(str(row.get(field, "NA")) for row in rows))


def git_commit(path: Path) -> str:
    try:
        return subprocess.check_output(["git", "-C", str(path), "rev-parse", "HEAD"], text=True).strip()
    except Exception:
        return "not available"


def main() -> None:
    setup.ensure_dirs()
    industry = setup.read_jsonl(setup.DATA_RAW / "IndustryOR.json")
    instruct = setup.read_jsonl(setup.DATA_RAW / "OR-Instruct-Data-3K.json")

    setup.write_jsonl(setup.DATA_SAMPLES / "industryor_first_10.jsonl", industry[:10])
    setup.write_jsonl(setup.DATA_SAMPLES / "or_instruct_first_10.jsonl", instruct[:10])

    released_rows = []
    for benchmark, path in setup.RELEASED_RESULT_FILES.items():
        rows = setup.read_jsonl(path)
        released_rows.append(
            {
                "benchmark": benchmark,
                "path": str(path.relative_to(setup.ROOT)),
                "rows": len(rows),
                "fields": first_keys(rows),
            }
        )

    setup.write_csv(
        setup.RESULTS_TABLES / "released_result_inventory.csv",
        released_rows,
        ["benchmark", "path", "rows", "fields"],
    )

    note = f"""# Data Inventory

## Official Sources

- Official paper: `original/paper/2405.17743v5.pdf`
- Official GitHub repository: `https://github.com/Cardinal-Operations/ORLM`
- Cloned commit in this workspace: `{git_commit(setup.ROOT / "original" / "code" / "ORLM")}`
- IndustryOR dataset: `CardinalOperations/IndustryOR`
- OR-Instruct sample: `CardinalOperations/OR-Instruct-Data-3K`
- Released ORLM-LLaMA-3-8B execution files: copied from `original/code/ORLM/results/`

## Downloaded Public Data

| File | Rows | Main Fields |
|---|---:|---|
| `data/raw/IndustryOR.json` | {len(industry)} | {first_keys(industry)} |
| `data/raw/OR-Instruct-Data-3K.json` | {len(instruct)} | {first_keys(instruct)} |

## IndustryOR Validation

- Rows: {len(industry)}
- Difficulty distribution: `{json.dumps(count_field(industry, "difficulty"), ensure_ascii=False)}`
- Example answer field: `{industry[0].get("en_answer")}`

## OR-Instruct Sample Validation

- Rows: {len(instruct)}
- Fields: {first_keys(instruct)}
- This is a public 3K sample, not the private/full 32,481-example training set described in the paper.

## Released Execution Files

| Benchmark | Rows | Local Path |
|---|---:|---|
"""
    for row in released_rows:
        note += f"| {row['benchmark']} | {row['rows']} | `{row['path']}` |\n"

    note += """
## Replication Scope Implication

The full training replication is not feasible in this assignment setting because the original paper fine-tunes 7B/8B-scale models and uses a full OR-Instruct dataset whose seed industrial cases are not fully public. The partial replication therefore focuses on reproducibly recomputing the benchmark execution accuracies from the authors' released ORLM-LLaMA-3-8B completions and execution results.
"""
    (setup.NOTES / "data_inventory.md").write_text(note, encoding="utf-8")


if __name__ == "__main__":
    main()
