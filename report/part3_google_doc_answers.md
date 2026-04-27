# 3. Implement and Execute Your Workflow

## 3.1. Execution Log

We executed the workflow using OpenAI Codex as the AI agent in a local coding environment. The main prompt was to act as the replication agent for this assignment, create a replication repository, download public ORLM data where possible, implement a partial replication, and document the results.

The agent created a local git repository named `orlm-replication-ps7` with folders for code, data, original materials, notes, results, and report files. It copied the assigned paper PDF into `original/paper/`, cloned the official ORLM repository from `https://github.com/Cardinal-Operations/ORLM`, and recorded the cloned commit `33bc47d0a1d1710d24ab839118bdf4cb89b9e31b`. It then downloaded the public Hugging Face datasets `CardinalOperations/IndustryOR` and `CardinalOperations/OR-Instruct-Data-3K`.

The agent found an important practical limitation: fully reproducing ORLM training is not feasible for this assignment because the paper fine-tunes 7B/8B-scale models, the full training process requires substantial GPU resources, and part of the original seed industry data is not fully public. The agent therefore implemented a meaningful partial replication using the authors' released ORLM-LLaMA-3-8B execution outputs. This allowed us to verify the data format, scoring rule, and benchmark-level results without rerunning full model inference.

Key successful moments were: public data download succeeded, the official repository contained released execution files, and the recomputed accuracies matched the paper's reported results up to rounding. The main struggle was that full local inference and training were not realistic in the available environment because the model checkpoint is about 16GB and COPT solver setup/licensing can be nontrivial.

## 3.2. Replication Results

Our partial replication recomputed the ORLM-LLaMA-3-8B benchmark accuracies from the official released `executed.jsonl` files. The scoring rule mirrors the official evaluation script: predicted and ground-truth optimal values are rounded, and a prediction is counted as correct if the relative error is within 5%. For `No Best Solution` cases, exact string matching is used.

| Benchmark | N | Correct | Original Reported | Our Recomputed Result | Difference |
|---|---:|---:|---:|---:|---:|
| NL4OPT | 245 | 210 | 0.857 | 0.857 | 0.01 percentage points |
| MAMO EasyLP | 652 | 537 | 0.823 | 0.824 | 0.06 percentage points |
| MAMO ComplexLP | 211 | 79 | 0.374 | 0.374 | 0.04 percentage points |
| IndustryOR | 100 | 38 | 0.380 | 0.380 | 0.00 percentage points |
| Micro Avg | 1208 | 864 | 0.714 | 0.715 | 0.12 percentage points |
| Macro Avg | NA | NA | 0.608 | 0.609 | 0.08 percentage points |

The replicated values match the paper's reported ORLM-LLaMA-3-8B row up to rounding. This validates the released completions, execution outputs, and scoring pipeline for the main benchmark comparison table. However, this is a partial replication rather than a full independent reproduction, because we did not retrain ORLM or rerun full 8B model inference locally.

## 3.3. Code Repository

The code repository is organized as `orlm-replication-ps7`. It includes a README, an instruction file, scripts for data inventory and result reproduction, downloaded public data, released execution outputs, and generated result tables. The main reproduction command is:

```bash
python3 code/run_all.py
```

The repository currently exists locally. After pushing it to GitHub, insert the public or instructor-accessible GitHub URL here.
