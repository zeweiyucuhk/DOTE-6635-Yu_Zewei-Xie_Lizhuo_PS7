# Data Inventory

## Official Sources

- Official paper: `original/paper/2405.17743v5.pdf`
- Official GitHub repository: `https://github.com/Cardinal-Operations/ORLM`
- Cloned commit in this workspace: `33bc47d0a1d1710d24ab839118bdf4cb89b9e31b`
- IndustryOR dataset: `CardinalOperations/IndustryOR`
- OR-Instruct sample: `CardinalOperations/OR-Instruct-Data-3K`
- Released ORLM-LLaMA-3-8B execution files: copied from `original/code/ORLM/results/`

## Downloaded Public Data

| File | Rows | Main Fields |
|---|---:|---|
| `data/raw/IndustryOR.json` | 100 | en_question, en_answer, difficulty, id |
| `data/raw/OR-Instruct-Data-3K.json` | 3000 | prompt, completion |

## IndustryOR Validation

- Rows: 100
- Difficulty distribution: `{"Medium": 41, "Hard": 20, "Easy": 39}`
- Example answer field: `219816.0`

## OR-Instruct Sample Validation

- Rows: 3000
- Fields: prompt, completion
- This is a public 3K sample, not the private/full 32,481-example training set described in the paper.

## Released Execution Files

| Benchmark | Rows | Local Path |
|---|---:|---|
| NL4OPT | 245 | `data/raw/released_results/NL4OPT.executed.jsonl` |
| MAMO EasyLP | 652 | `data/raw/released_results/MAMO_EasyLP.executed.jsonl` |
| MAMO ComplexLP | 211 | `data/raw/released_results/MAMO_ComplexLP.executed.jsonl` |
| IndustryOR | 100 | `data/raw/released_results/IndustryOR.executed.jsonl` |

## Replication Scope Implication

The full training replication is not feasible in this assignment setting because the original paper fine-tunes 7B/8B-scale models and uses a full OR-Instruct dataset whose seed industrial cases are not fully public. The partial replication therefore focuses on reproducibly recomputing the benchmark execution accuracies from the authors' released ORLM-LLaMA-3-8B completions and execution results.
