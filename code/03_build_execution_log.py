from __future__ import annotations

from pathlib import Path

from importlib.machinery import SourceFileLoader


setup = SourceFileLoader("setup", str(Path(__file__).with_name("00_setup.py"))).load_module()


def main() -> None:
    setup.ensure_dirs()
    log = """# Execution Log for PS7 Part 3

## Agent and Tools Used

- Agent/tool: OpenAI Codex in the local Codex desktop environment.
- User instruction: use Codex as the agent for the assignment, create a replication repository, download data where possible, and execute a partial replication following the designed workflow.
- Main prompt idea: inspect the ORLM paper and official repository, build a practical partial replication workflow, download public datasets, recompute released benchmark results, and document limitations.

## Steps Completed

1. Created a local git repository named `orlm-replication-ps7`.
2. Created the project structure: `code/`, `data/`, `original/`, `notes/`, `results/`, and `report/`.
3. Copied the assigned ORLM paper PDF into `original/paper/`.
4. Cloned the official ORLM GitHub repository into `original/code/ORLM`.
5. Downloaded public Hugging Face data:
   - `CardinalOperations/IndustryOR`, 100 benchmark rows.
   - `CardinalOperations/OR-Instruct-Data-3K`, 3,000 training sample rows.
6. Copied the official released ORLM-LLaMA-3-8B execution results for NL4OPT, MAMO EasyLP, MAMO ComplexLP, and IndustryOR into `data/raw/released_results/`.
7. Wrote scripts to inventory data and recompute benchmark execution accuracy.
8. Ran the scripts and produced:
   - `notes/data_inventory.md`
   - `results/tables/released_result_inventory.csv`
   - `results/tables/table2_reproduction.csv`
   - `results/tables/table2_reproduction.md`
   - `results/tables/discrepancy_examples.csv`

## Key Successes

- The public IndustryOR and OR-Instruct sample datasets were downloaded successfully.
- The official repository includes released `executed.jsonl` files, allowing the scoring pipeline to be checked without rerunning 8B model inference.
- Recomputed ORLM-LLaMA-3-8B accuracies match the paper's reported benchmark row up to rounding.

## Human/Agent Interventions Needed

- Full model fine-tuning was not attempted because it requires substantial GPU resources and the full/private seed data are not completely public.
- Full local inference with ORLM-LLaMA-3-8B was not attempted because the model checkpoint is about 16GB and requires suitable GPU memory.
- Local code execution with COPT was not rerun because solver licensing and installation are nontrivial; instead, the replication validates the authors' released execution outputs.

## Current Replication Status

This is a meaningful partial replication. It verifies the public materials, data format, official released model outputs, execution-result files, and aggregate scoring used for the paper's main benchmark comparison. It does not independently reproduce the original training process.
"""
    (setup.RESULTS_LOGS / "execution_log.md").write_text(log, encoding="utf-8")


if __name__ == "__main__":
    main()
