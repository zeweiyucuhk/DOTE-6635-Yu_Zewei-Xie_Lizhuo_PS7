# Table 2 Reproduction from Released ORLM Executions

This table recomputes execution accuracy from the official released ORLM-LLaMA-3-8B `executed.jsonl` files. It does not rerun 8B model inference locally.

| Benchmark | N | Correct | Paper Reported | Recomputed | Difference (pp) |
|---|---:|---:|---:|---:|---:|
| NL4OPT | 245 | 210 | 0.857 | 0.857 | 0.01 |
| MAMO EasyLP | 652 | 537 | 0.823 | 0.824 | 0.06 |
| MAMO ComplexLP | 211 | 79 | 0.374 | 0.374 | 0.04 |
| IndustryOR | 100 | 38 | 0.380 | 0.380 | 0.00 |
| Micro Avg | 1208 | 864 | 0.714 | 0.715 | 0.12 |
| Macro Avg |  |  | 0.608 | 0.609 | 0.08 |

## Scoring Rule

I mirrored the official execution script's scoring logic: predicted and ground-truth optimal values are rounded, then treated as correct if the relative error is within 5%; exact string matching is used for `No Best Solution` cases.

## Interpretation

The recomputed benchmark accuracies match the paper's reported ORLM-LLaMA-3-8B row up to rounding. This validates the released completions, code-execution outputs, and benchmark-level scoring pipeline. It is a partial replication because it starts from the authors' released model outputs rather than rerunning full 8B inference or fine-tuning.
