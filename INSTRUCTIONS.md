# Agentic Replication Instructions

## Phase 0: Setup

1. Create the project folders shown in `README.md`.
2. Copy the assigned ORLM paper PDF into `original/paper/`.
3. Clone the official repository:

```bash
git clone --depth 1 https://github.com/Cardinal-Operations/ORLM.git original/code/ORLM
```

4. Download public datasets from Hugging Face:

```bash
curl -L https://huggingface.co/datasets/CardinalOperations/IndustryOR/resolve/main/IndustryOR.json -o data/raw/IndustryOR.json
curl -L https://huggingface.co/datasets/CardinalOperations/OR-Instruct-Data-3K/resolve/main/OR-Instruct-Data-3K.json -o data/raw/OR-Instruct-Data-3K.json
```

5. Copy the official released execution results into `data/raw/released_results/`.

Stop-and-check: confirm the paper, official code, datasets, and released execution files are present.

## Phase 1: Understand the Paper

1. Summarize the paper's research question: whether open-source LLMs can be trained for automated optimization modeling.
2. Document OR-Instruct: expansion, objective/constraint alteration, rephrasing, multiple modeling techniques, and filtering.
3. Document the benchmark task: natural language question to mathematical model and executable COPT code.
4. Document the main benchmark datasets: NL4OPT, MAMO EasyLP, MAMO ComplexLP, and IndustryOR.
5. Document the evaluation metric: execution accuracy from predicted optimal value versus ground truth.

Stop-and-check: confirm the agent understands that the core reproducible unit is benchmark execution accuracy, not a conventional regression table.

## Phase 2: Data Inventory

Run:

```bash
python3 code/01_inventory_data.py
```

Review:

- `notes/data_inventory.md`
- `data/samples/industryor_first_10.jsonl`
- `data/samples/or_instruct_first_10.jsonl`
- `results/tables/released_result_inventory.csv`

Stop-and-check: confirm row counts, fields, licenses, and public/private limitations.

## Phase 3: Partial Replication

Run:

```bash
python3 code/02_reproduce_released_results.py
```

This recomputes accuracy from the authors' released `executed.jsonl` files. The script mirrors the official scoring logic: round predicted and ground-truth optimal values, then count a prediction as correct if relative error is within 5%.

Review:

- `results/tables/table2_reproduction.md`
- `results/tables/table2_reproduction.csv`
- `results/tables/discrepancy_examples.csv`

Stop-and-check: confirm recomputed results match the paper's reported row up to rounding. If they do not, inspect dataset versions, scoring tolerance, and released result file versions.

## Phase 4: Documentation

Run:

```bash
python3 code/03_build_execution_log.py
```

Then update:

- `README.md`
- `report/part3_google_doc_answers.md`
- final GitHub repository link after publishing

Final checkpoint: confirm the repository can be rerun from `python3 code/run_all.py`.
