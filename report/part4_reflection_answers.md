# 4. Reflection and Lessons Learned

## 4.1. What Worked Well?

The most effective part of our workflow was the staged separation between paper understanding, materials inventory, and executable replication. Before trying to run any code, the agent first identified the core replication target of this paper: benchmark execution accuracy for ORLM-generated optimization models. This prevented us from treating the paper like a standard econometric replication and helped us adapt the workflow to a computational machine learning paper.

The AI agent performed well in repository setup, reading the official ORLM repository structure, identifying public Hugging Face datasets, downloading `IndustryOR` and `OR-Instruct-Data-3K`, and writing scripts to recompute benchmark accuracy. It also correctly identified that full model training was not realistic for this assignment because the paper uses 7B/8B-scale models, substantial GPU resources, and partially non-public seed industry data. This was useful because it helped us choose a realistic partial replication rather than making an unsupported claim of full replication.

The design choices that contributed most to smooth execution were modular scripts, explicit data inventory, and a clear stop-and-check logic. The repository has separate scripts for data inspection, result reproduction, and execution-log generation. This made the pipeline easy to rerun using `python3 code/run_all.py`. The workflow also produced concrete outputs, including `notes/data_inventory.md`, `results/tables/table2_reproduction.csv`, and `results/tables/table2_reproduction.md`, so the replication evidence is not only described verbally but also stored in files.

## 4.2. What Went Wrong?

The main limitation was that a full replication of the ORLM paper is computationally expensive. The original paper fine-tunes large open-source models such as LLaMA-3-8B and evaluates generated COPT solver code. In our environment, downloading and running the full ORLM-LLaMA-3-8B checkpoint was not practical, and full fine-tuning was beyond the available compute budget. In addition, the COPT solver setup and licensing could have created additional barriers for rerunning every generated optimization program locally.

Another issue was data availability. The public `OR-Instruct-Data-3K` dataset is only a sample of the OR-Instruct data, while the paper describes a much larger synthetic training set built from 686 initial industry cases and 32,481 final examples. Because the seed industry cases are partly based on previous industrial projects and are not fully public, we could not reproduce the entire data generation and training pipeline from scratch.

The agent also initially faced practical infrastructure problems. Network access required permission, the local Python environment did not include all machine learning packages such as `datasets`, and the first GitHub push attempt failed because of authentication or HTTP transfer issues. These were handled by using direct public JSON downloads instead of relying on the Hugging Face `datasets` package, narrowing the replication scope to scripts that use the Python standard library, and retrying the GitHub push with adjusted Git HTTP settings.

We did not observe serious hallucination in the final outputs, but this was partly because the workflow forced the agent to ground claims in downloaded files, official repository contents, and generated result tables. Where the agent could not fully verify something, such as full training reproducibility, we documented it as a limitation rather than treating it as completed.

## 4.3. Workflow Improvements

If starting over, I would add an earlier resource-feasibility checkpoint before designing the replication plan. For computational papers, this checkpoint should explicitly ask: What GPU memory is available? Is the model checkpoint small enough to run locally? Is the solver available and licensed? Are the full training data public? This would make the replication scope clearer from the beginning and prevent wasting time on infeasible full-training plans.

I would also add a stricter data provenance table. For every dataset, model checkpoint, and result file, the workflow should record the source URL, commit hash or Hugging Face revision, license, download date, file size, row count, and whether it is original data, generated data, released model output, or our own output. This would make the replication package more auditable.

For robustness, I would extend the partial replication in two directions. First, if a COPT license is available, I would rerun a small subset of the released generated code locally to verify that the execution environment reproduces the same optimal values. Second, if GPU resources are available, I would run ORLM-LLaMA-3-8B inference on a small sample of IndustryOR examples and compare those fresh completions with the released completions. These additions would move the project from "released-output validation" closer to an independent end-to-end replication.

To make the workflow more generalizable to other computational papers, I would separate replication targets into tiers: minimum viable replication, released-output validation, inference replication, training replication, and extension. This tiered design is useful because many modern AI papers cannot be fully reproduced under ordinary classroom compute constraints, but they can still be meaningfully audited through public data, code, model cards, released predictions, and partial reruns.

## 4.4. Broader Implications

Agentic workflows can make academic replication more systematic and transparent. A well-designed agent can quickly inspect repositories, identify missing materials, create reproducible project structures, write validation scripts, and produce logs of what was attempted. This can reduce the time cost of replication and make it easier for students, reviewers, and researchers to audit computational papers.

For peer review, agentic workflows could help reviewers move beyond verbal claims of reproducibility. Instead of only reading a paper and checking whether code exists, reviewers could run a structured workflow that verifies data availability, dependency setup, benchmark scoring, and result regeneration. For collaborative research, these workflows can also make handoffs cleaner because each phase produces concrete artifacts such as data inventories, discrepancy logs, result tables, and README files.

The risks are also serious. AI agents can produce polished but incorrect explanations, misunderstand model specifications, silently change evaluation rules, or accept released results without enough independent checking. In empirical and computational research, this could lead to hallucinated citations, wrong data transformations, incorrect statistical claims, or overconfident replication reports. These risks are especially high when users treat the AI output as final without human review.

The best mitigation is to keep humans in the loop at critical checkpoints. Agents should be required to show file inventories, code, intermediate outputs, scoring rules, and discrepancy logs before moving on. Claims should be linked to specific files or executed scripts. For computationally infeasible steps, the workflow should explicitly label them as limitations rather than hiding them. In this project, the most important lesson is that agentic workflows are not a substitute for research judgment; they are a way to make that judgment more structured, inspectable, and reproducible.

AI use disclosure: We used OpenAI Codex as the agent to create the repository, download public data, inspect the official ORLM materials, write reproduction scripts, run the partial replication, push the GitHub repository, and draft this reflection. The prompts asked Codex to act as the assignment's replication agent and to document what worked, what failed, and how the workflow could be improved.
