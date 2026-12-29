# Labelled image recognition and classification

## 1. Overview

**The main decision is whether the evidence supports a research question worth testing.** Start with one image, one reference label and one predicted class. Follow the choices that turn a captured scene into that prediction. Where does the system fail, who bears the cost, and what have researchers already tried?

| Goal | What the team hands over |
| --- | --- |
| **C · Find context** | A short history of the decisions in an image pipeline. Each transition identifies a practical problem, a method, evidence of its effect and a remaining limitation. |
| **R · Find and challenge research gaps** | A comparison of the closest studies and a decision to advance at most one measurable question, narrow it, defer it or stop. This is the main deliverable. |

**First pair of tasks** · One person can define the task in **C1** while another screens abstracts in **R1** using the [existing scope](../notes/review-protocol.md). Compare the two before accepting papers. `tducn`, Tony, and Ân can choose any open role in [Claim task](#3-claim-task).

Use 2D and 3D imaging to explain how an input and its label are defined. Keep detection, segmentation, retrieval and multi-label prediction separate when comparing scores. Reuse the [historical synthesis](../topics/01_image_processing_and_recognition/review.md) and [dataset notes](../topics/02_datasets_and_evaluation/datasets.md). The [existing candidates](../topics/03_model_selection_and_research_gaps/gaps.md) are leads. A different limitation can emerge from any pipeline stage.

## 2. Works

### Priority matrix

| Review priority | Easier | Harder |
| --- | --- | --- |
| **Must do** | **Start here.** Define the image and label (C1), map image capture (C2) and screen abstracts (R1). | **Reserve the most time here.** Explain pipeline changes (C3–C5), verify evidence (R2–R3) and challenge each proposed gap (R4–R6). |
| **Outside this review** | **Skip.** Copying abstracts, listing model names and ranking scores from unrelated benchmarks. | **Defer.** Cataloguing every sensor, rebuilding every pipeline or training a model before choosing a question. |

[Claim a task](#3-claim-task) from the **Must do** row. Start C1 and R1 in parallel. Once two comparable papers are checked, begin looking for unresolved questions in R3.

### C · Find context

Use the questions as outlines. Add only the missing material to the linked notes. End each handoff with a limitation or an explicit statement that the sources establish none.

| ID | Question to investigate | Handoff and completion criterion | Needs |
| --- | --- | --- | --- |
| **C1** | What is an image? How do a scene, a physical image, a digital sample and a labelled example differ? Who decides the target when several objects appear? | In the [protocol](../notes/review-protocol.md), define the unit, input, label source, output and error. Give one included and one ambiguous case. | Existing protocol |
| **C2** | How did image formation, capture and storage change? What distinguishes a 2D photograph of a 3D scene, a depth map and a volume? | Add a sourced timeline to [origins](../topics/01_image_processing_and_recognition/origins.md). For each transition show the device, what was recorded, what was lost and how that affects recognition on real images. | C1 |
| **C3** | How did processing lead to classification? Where did thresholding, filtering, edges, features, templates and neighbour rules enter? | In the [synthesis](../topics/01_image_processing_and_recognition/review.md), follow one image from a single operation to a hand-built classifier. Mark where labels enter, give a failure example and cite the source figure or table. | C1 |
| **C4** | Why learn local filters? Which problems motivated shared weights, pooling and supervised updates? Which ideas did the authors credit? | Extend the [digit notes](../topics/01_image_processing_and_recognition/digits.md). Trace a shifted digit through a fixed rule and a CNN. Connect the mechanism to an application, a source comparison and a case where information can be lost. | C3 and relevant R2 records |
| **C5** | What changed from a fixed pipeline to end-to-end training and then to pretrained features? Why did each stage change? | Add a side-by-side pipeline table to [datasets](../topics/02_datasets_and_evaluation/datasets.md). Trace source → label → split → preprocessing → representation → classifier → evaluation → use. Mark fixed and learned steps, cost, leakage risks and what each comparison isolates. Use [D3](PLAN.md#4-d3--why-cnns-and-what-changed-later) for model comparisons. | C2, C4 and relevant R2 records |

### R · Find and challenge research gaps

Start with the first comparable pair of papers. Repeat R2–R5 when a closer paper appears. Keep each proposed question tied to the pipeline stage where the problem occurs.

| ID | Work | Handoff and completion criterion | Needs |
| --- | --- | --- | --- |
| **R1** | Screen titles and abstracts. Search by task, failure, constraint and method synonyms. Start with arXiv, check the publication record and use surveys or Medium for discovery. | Add dated queries and screening decisions to the [search log](../logs/source-search-history.md). Mark each lead **read**, **hold** or **exclude**, with a reason and the claim to check. Confirm the scope with C1. | Existing protocol |
| **R2** | Read each retained paper in full, including relevant appendices. Trace the motivation in the introduction, cited predecessors in the methods and results in the tables. | Complete the paper card below in the relevant topic note. Add each checked claim to [evidence.csv](../notes/evidence.csv). Flag partial access. Separate an author's claim of novelty from what the comparison demonstrates. | R1 and C1 |
| **R3** | Group papers by the same task and outcome. Look for recurring failures, reversed rankings, trade-offs and untested conditions that affect a real decision. Check whether data, splits or budgets explain the difference. | Add comparison rows to the [gap review](../topics/03_model_selection_and_research_gaps/gaps.md). State one precise unresolved question per signal, or explain why the comparison fails. | R2 records and a matching C task |
| **R4** | Try to disprove each question. Search synonyms, contrary findings and equivalent methods. Follow references and citing papers from the closest study. | Log queries, cutoff, inaccessible sources and the last pass. In the gap review cite the closest result by page or table. Mark the question solved, partly answered, conflicting or unresolved. Repeat until a pass adds no decision-changing evidence or record the search limit. | R3 |
| **R5** | Check whether the difference matters and can be measured. Identify the affected user, decision, minimum useful change, baseline, data rights, labels, splits, predictions and resources. | Record available and missing inputs in the gap review. Specify the measurement unit and a result that would make the idea unhelpful. Give a reason for any proposed threshold. | R3, in parallel with R4 |
| **R6** | Compare all candidates with the [D4 decision table](PLAN.md#candidate-decision-table). Have the other reader challenge the strongest candidate. | Add a decision card for each candidate. Advance at most one to proposal review. Document why the rest were dropped or deferred. If none survives, state which missing evidence could reopen the question. | C1–C5 and R1–R5 |

### Templates to copy into the research notes

**Paper card** · Fill the first two lines from the abstract. Complete the rest from the paper and its cited sources. Use “unknown” where evidence is missing.

```text
Paper ID / version / venue / URL / search ID / reading coverage =
Practical problem / affected user / proposed approach / reason to read or exclude =
Why the authors define the problem or objective this way / alternative definition =
Credited predecessor and location / what was inherited / what changed =
Contribution (new method, adaptation, application, evaluation or unclear) / evidence =
Data and labels / independent unit / split / pipeline stage / fixed and changed factors =
Baseline / metric and unit / denominator / result / page, figure or table / evidence ID =
Author-stated limit / reader inference / competing explanation / next search =
```

**Comparison table** · Copy one row per comparable result. Separate results with incompatible targets or evaluation protocols.

| Evidence ID | Task and labels | Data, split and budget | Method vs baseline | Metric and result | Failure or confound | Open question |
| --- | --- | --- | --- | --- | --- | --- |
| … | … | … | … | … | … | … |

**Decision card** · Copy into the gap review after R4 and R5.

```text
Candidate / pipeline stage / affected decision =
For [population] under [constraint], does [change] improve [metric] over [baseline]?
Recurring evidence IDs / independent check / strongest contrary evidence =
Closest study and location / exact difference still unresolved / search limits =
Data available and missing / useful effect and unit / reason it matters =
What would rule out novelty? / What would rule out practical value? =
Advance, narrow, defer or drop / reason / reviewer / next evidence needed =
```

### How to turn a finding into a question

1. **Find a trade-off.** In [P06-C1](../notes/evidence.csv), changing Naive Bayes to linear SVM reduced overall error from 28% to 15% and raised column-minimum recall from 44% (`buildings`) to 55% (`phones`), while `phone` recall itself fell from 70% to 55%. The [dataset notes](../topics/02_datasets_and_evaluation/datasets.md) and [FINAL.md §2.2](../FINAL.md#22-p06-cho-thấy-mất-gì-khi-chỉ-nhìn-điểm-tổng) describe why protecting a designated class differs from maximizing minimum recall.
2. **Name the decision.** If missing phones is costly, would choosing a classifier with a minimum phone recall requirement reduce misses on independent images at an acceptable overall error? The application must justify the threshold.
3. **Try to rule it out.** Search for “recall constrained classification” and “class-specific error constraints”. Check which papers already evaluate that decision under comparable labels, splits and budgets. Drop the claim of novelty if they answer it.
4. **Check the data.** The [VIBES records](../topics/03_model_selection_and_research_gaps/vibes-ties.csv) illustrate a different issue, ties in aggregate validation accuracy. Those scores cannot establish which classes were missed. A missing data field alone cannot establish a research gap.

## 3. Claim task

`tducn`, Tony, and Ân can each claim a row by editing this table on GitHub. Check the latest copy, replace the owner dash with your name, enter the date and set the state to **Claimed**. Leave an occupied row with its owner. A second reader signs up as reviewer to verify single-reviewer notes independently.

When a dependency is missing, use **Blocked** and name the missing item in the last column. For **Review**, link the exact note, evidence ID or search entry. The other reader checks the source and completion criterion before marking **Done**. To release work, leave a handoff link, clear the owner and return the row to **Open**.

| ID | Task | Owner | Claimed on | Reviewer | State | Evidence or blocker |
| --- | --- | --- | --- | --- | --- | --- |
| C1 | Image and label | — | — | — | Open | — |
| C2 | Capture history and dimensions | — | — | — | Open | — |
| C3 | Operations to classifiers | — | — | — | Open | — |
| C4 | Why CNNs | — | — | — | Open | — |
| C5 | Pipeline comparison | — | — | — | Open | — |
| R1 | Abstract screening | — | — | — | Open | — |
| R2 | Full texts and method origins | — | — | — | Open | — |
| R3 | Comparable failures | — | — | — | Open | Single-reviewer draft ready in [FINAL.md §3.1, §3.7](../FINAL.md#37-kiểm-tra-độc-lập-trên-dự-đoán-công-khai) (`P15`, `P68`–`P69`); awaits human `L4` claim & `K <= 100` `A != B` check |
| R4 | Closest work and counterevidence | — | — | — | Open | Single-reviewer `S1`–`S30` draft ready in [FINAL.md §3.2, §3.6, §6.4](../FINAL.md#36-phản-biện-g1-từ-các-công-trình-gần-nhất) (`P13`, `P50 v2`, `P59`–`P67`); **awaits human `L4` second reader (§3.1)** |
| R5 | Value and feasibility | — | — | — | Open | Single-reviewer draft ready in [FINAL.md §1, §3.5, §7.2](../FINAL.md#72-g1-còn-thiếu-gì-để-qua-d45); blocker: application-grounded `delta`/`epsilon` & CV/Ridge budget lock |
| R6 | Candidate decision | — | — | — | Open | Pre-`D4.5` hold verdict in [FINAL.md §7](../FINAL.md#7-quyết-định-trước-d5) (`G1` held in `D4`); **blocked on human `L4` sign-off on `R4`–`R5`** |

This table records individual handoffs. [ROADMAP.md](ROADMAP.md) records phase completion. A claim reserves work within the [approved scope](PLAN.md). New experiments require a separate decision.

### 3.1. Focused L4 Second-Reader Package for G1 (Pre-D4.5 Gate)

To complete **Level L4 (`Human second reader`)** in [PLAN1.md](../PLAN1.md) without re-reading all 81 ledger rows from scratch, one human team member (`tducn`, `Tony`, or `Ân` — distinct from the original drafter) should claim **`Reviewer`** on **`R4` / `R6`** above and independently verify the **five decision-driving items** below (~30–45 minutes):

1. **`P13-C1` & `P13-C2` (Baseline parity & implicit tie-break):** Open [Yang et al. ICML 2023](https://proceedings.mlr.press/v202/yang23s/yang23s.pdf) Table 5 (p. 7) & Table 12 (p. 21) to confirm `Max worst-class` vs `Max balanced accuracy` (`Rule A` equivalent) differs by `+0.9 pp` (`-1.8` vs `-2.7`) and `+1.0 pp` (`-2.4` vs `-3.4`), and inspect [`SubpopBench` `model_selection.py` L218–257](https://github.com/YyzHarry/SubpopBench/blob/main/subpopbench/learning/model_selection.py#L218-L257) (`ValWorstAccAttributeNo` + `.argmax` tie handling).
2. **`P50-C1` (`v2` two-step `L2` selection overlap):** Open [Deng, Lin & Yang `arXiv:2610.06846v2`](https://arxiv.org/pdf/2610.06846v2) §3.2 (p. 5), Table 1 (p. 8), and App. A–B (pp. 16–18) to confirm `raw` / `class-balanced` heads select per-backbone `L2` by `validation worst-class accuracy, tie-broken by overall accuracy`, and verify why fixed-`L2` rows (`+20.9` / `+31.2 pp` vs `+15.7 pp`) do not isolate multi-backbone tie-breaking (`B - C`).
3. **`P59-C1` (Closest low-shot backbone-selection precedent):** Open [Zhang et al. *Boundary Mass* `arXiv:2611.11525v1`](https://arxiv.org/pdf/2611.11525v1) §5.2.4 (p. 9), Tables 27–28 (p. 22), and [`near_tie_selection.py` L87–111](https://github.com/qqaqq-code/boundary_mass/blob/93f2f54114fe5e5c176bc5eebf7b69e0ee103d56/experiments/near_tie_selection.py#L87-L111) to confirm their 2-step shortlist ranks 4 frozen backbones on 40 binary CIFAR-100 pairs by predicted label-budget `near ties` + boundary mass (vs `G1` multiclass exact min-recall ties and out-of-sample worst-class recall `pp`).
4. **`P60-C1`–`P65-C1` (Tie-breaking & objective-equivalence comparators):** Spot-check [Marchenko & Somov `arXiv:2611.40858v1`](https://arxiv.org/pdf/2611.40858v1) App. F Table 17 (p. 24: 3 prompt tie-breakers), [Liu et al. `arXiv:2609.39934v2`](https://arxiv.org/pdf/2609.39934v2) pp. 5 & 21, [Nikolaou `arXiv:2612.00586v1`](https://arxiv.org/pdf/2612.00586v1) pp. 6 & 24, [ProME `arXiv:2608.13190v1`](https://arxiv.org/pdf/2608.13190v1) pp. 6–7, [CCDB `arXiv:2504.17314v3`](https://arxiv.org/pdf/2504.17314v3) Fig. 7 p. 14, and [LaBonte et al. NeurIPS 2024](https://papers.nips.cc/paper_files/paper/2024/file/dc4db2ff2c1aefce3b594f821ea82fe6-Paper-Conference.pdf) Table 1 p. 7 (optionally replaying the `S30-1`–`S30-3` OpenAlex seed + title regex in [source-search-history.md](../logs/source-search-history.md)).
5. **`P68-C1` & `P69-C1` (Public-prediction `W = 0` & dominance check):** Review the 39-line exact bitmask DP in [FINAL.md §3.7](../FINAL.md#37-kiểm-tra-độc-lập-trên-dự-đoán-công-khai) (`ImageNet-X@df7fd54` `99.9999%` `W = 0` at `m = 4` across 1,000 classes; `DS3Lab@b56c738` full-set dominance) and record the human reviewer's `D4.5` decision: **Advance `G1` to `D5`** (with `Rule D`/`Rule E` alongside `Rule B` and locked `delta`/`epsilon`), **Hold for a zero-GPU `K <= 100` `A != B` recurrence check**, or **Pivot to Tier-2 `G6`/`G7`/`G9` (with `PLAN.md` §7 sign-off)**.
