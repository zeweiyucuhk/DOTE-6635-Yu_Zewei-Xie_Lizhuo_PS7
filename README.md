# ORLM Replication for PS7

This repository is a partial replication package for:

Huang et al., "ORLM: A Customizable Framework in Training Large Models for Automated Optimization Modeling" (`arXiv:2405.17743v5`).

The assignment goal is to demonstrate a functioning agentic replication workflow. A full replication of ORLM training is not feasible in this setting because the original paper fine-tunes 7B/8B-scale models and relies partly on non-public seed industrial cases. This repository therefore focuses on a reproducible partial replication:

- inventory the public ORLM materials;
- download public benchmark/training sample data;
- use the authors' released ORLM-LLaMA-3-8B execution outputs;
- recompute benchmark execution accuracy for the paper's main performance table;
- document limitations and discrepancies.

## Repository Structure

```text
code/
  00_setup.py
  01_inventory_data.py
  02_reproduce_released_results.py
  03_build_execution_log.py
  download_public_data.sh
  run_all.py
data/
  raw/
  samples/
notes/
  data_inventory.md
original/
  paper/
  code/
results/
  logs/
  tables/
report/
  part3_google_doc_answers.md
```

## Data and Materials

Downloaded public data:

- `CardinalOperations/IndustryOR`: 100 benchmark problems.
- `CardinalOperations/OR-Instruct-Data-3K`: public 3,000-example OR-Instruct sample.

Official repository:

- `https://github.com/Cardinal-Operations/ORLM`
- Local clone commit used here: `33bc47d0a1d1710d24ab839118bdf4cb89b9e31b`

Released result files copied from the official repository:

- `NL4OPT.q2mc_en.ORLM-LLaMA-3-8B/executed.jsonl`
- `MAMO.EasyLP.q2mc_en.ORLM-LLaMA-3-8B/executed.jsonl`
- `MAMO.ComplexLP.q2mc_en.ORLM-LLaMA-3-8B/executed.jsonl`
- `IndustryOR.q2mc_en.ORLM-LLaMA-3-8B/executed.jsonl`

## How to Reproduce

Use Python 3.10+; no GPU is required for the partial replication scripts.

```bash
python3 code/run_all.py
```

This generates:

- `notes/data_inventory.md`
- `results/logs/execution_log.md`
- `results/tables/released_result_inventory.csv`
- `results/tables/table2_reproduction.csv`
- `results/tables/table2_reproduction.md`
- `results/tables/discrepancy_examples.csv`

To redownload public data and clone the official repository, inspect and run:

```bash
bash code/download_public_data.sh
```

## Main Result

The recomputed ORLM-LLaMA-3-8B accuracies match the paper's reported benchmark row up to rounding:

| Benchmark | N | Correct | Paper Reported | Recomputed |
|---|---:|---:|---:|---:|
| NL4OPT | 245 | 210 | 0.857 | 0.857 |
| MAMO EasyLP | 652 | 537 | 0.823 | 0.824 |
| MAMO ComplexLP | 211 | 79 | 0.374 | 0.374 |
| IndustryOR | 100 | 38 | 0.380 | 0.380 |
| Micro Avg | 1208 | 864 | 0.714 | 0.715 |
| Macro Avg |  |  | 0.608 | 0.609 |

## Limitations

This is not a full independent reproduction of model training or inference. It validates the public data inventory, released execution outputs, and scoring pipeline. Full replication would require sufficient GPU resources, the full training dataset, exact model checkpoints, and COPT solver setup.
