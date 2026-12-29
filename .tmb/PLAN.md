# From Digital Images to Modern Image Classification — Research Plan

**Project state on 24 December 2026:** D1 and D2 were approved and completed as documented in [ROADMAP.md](ROADMAP.md). The user requested preliminary gap research; it remains exploratory. D3–D5 are not approved as a full execution commitment. The target is a defensible, evidence-backed research question, not a history-only survey.

## Starting point

Follow the chain from physical image acquisition, through early image-processing algorithms and labelled recognition, to learned convolutional features and later models. Then compare existing research methods before proposing a narrow, valuable gap. A gap begins with prior methods and their evidence, not with a preferred implementation.

## 1. Sequence and decision gates

| Phase | Work | Decision / output |
|---|---|---|
| D1 · Scope and source control | Define a classification unit; log searches; identify source versions; read a first set of primary papers fully. | Evidence protocol and auditable source table. Completed. |
| D2 · Digitization to labels | Trace image sampling and early processing; locate where labels enter; compare lookup, nearest-neighbour, learned local features, and evaluation protocols. | Historical mechanism review with claims limited to the source. Completed. |
| D3 · Model comparisons | Explain why shared local filters and CNNs were used, then compare later approaches with controlled evidence. | Mechanism comparison and reproducible evidence rows. Waiting for approval. |
| D4 · Falsify candidate gaps | Search supporting and contrary terms; trace prior citations; compare closest work and available data; define what would invalidate each candidate. | One candidate that passes the evidence gate, or a documented stop. Preliminary search only. |
| D5 · Proposal | Specify question, data, labels, splits, baselines, metrics, uncertainty, compute, and stop criteria before running experiments. | Reviewable protocol; no experiment before approval. |

A phase is complete only when its exit evidence is recorded in ROADMAP.md. The plan owns intended work; the roadmap records current state. Do not infer epistemic confidence from completion percentage.

## 2. D1 · Scope and search protocol

### D1.1 · Prediction unit

A unit is one static image with a specified boundary and one target label from a known class set. Distinguish single-label classification from multi-label output, localization, segmentation, retrieval, clustering, and detection. If abstention is permitted, report coverage and conditional error. Where images share a person, scene, or object, use source-aware splits and check duplicates before learned transforms. These are review criteria; do not claim historical papers met them without evidence.

### D1.2 · Find and screen literature

1. Search broadly by mechanism, including history before 1979; review 1979 through the query date, then check the latest two years separately. Prefer accessible arXiv full texts where relevant, and verify published versions through DOI, proceedings, journal, or author repositories. Use Medium and surveys to discover terminology, then cite primary work for evidence.
2. Preserve date, platform, exact query, filters, ordering, result rows actually inspected, access limits, and source ID for every search. Record zero-result searches. Separate keyword discovery from citation chasing.
3. Deduplicate by DOI, arXiv ID, authors, and title. Keep preprint and publication dates distinct; cite the exact version and table when values differ. Verify peer-review status at the venue.
4. Screen titles/abstracts to assign a topic, then read every retained full text and relevant appendix. Keep historical sources that explain mechanisms/data and comparisons with traceable tasks, data, baselines, and metrics. Record full-text exclusion reasons. Keep inaccessible papers separate; lack of access is not evidence of missing results.
5. Separate author-reported results, reader recalculations, interpretation, and proposals. Flag missing independent test sets, duplicate source images, test-based configuration selection, unequal budgets, and absent uncertainty. Recheck conclusion-driving values against source tables. State when only one reviewer screened.

### D1.3 · Initial reading set

The completed D1/D2 ledger covers nine full-text versions and 119 pages: Kirsch et al. 1957; Bledsoe and Browning 1959; Cover and Hart 1967; Fukushima 1979 and 1980; LeCun et al. 1989 and 1998; Csurka et al. 2004; Deng et al. 2009. P04a and the Japanese 1979 journal full text are not counted because only citation/library records were checked. See [protocol](../notes/review-protocol.md), [source notes](../topics/01_image_processing_and_recognition/origins.md), [digits](../topics/01_image_processing_and_recognition/digits.md), [datasets](../topics/02_datasets_and_evaluation/datasets.md), and [evidence.csv](../notes/evidence.csv).

## 3. D2 · From image digitization to classification

Explain separately: physical sensing, spatial sampling, quantization, storage, hand-coded image operations, feature/representation, label assignment, decision rule, and evaluation. At each transition record input, output, mechanism, resource constraints, evidence, and remaining failure mode. Avoid declaring a “first” without primary-source evidence.

Use the early scanner and labelled character system to answer when class labels entered. Compare a fixed representation with nearest-neighbour storage, hand-designed descriptors, self-organizing hierarchies, and supervised weight updates. Include counterexamples where aggregation loses information or aggregate accuracy hides class-specific harm. Treat historical illustrations without denominators as demonstrations, not measured accuracy. Keep digit benchmarks separate from natural-image tasks.

**D2 exit:** each transition has a primary source and page/figure; dataset, split, denominator, and metric are described when available; evidence and inference are labelled separately. D2 is complete in the current ledger.

## 4. D3 · Why CNNs, and what changed later?

Track a shifted stroke through three mechanisms: fixed position-specific templates, a shared filter applied at multiple positions, and learned features. For a one-channel 5×5 input with a 3×3 filter, stride 1, no padding, and no bias, nine output positions require 81 weights if each uses an independent filter, or 9 shared weights. This is a parameter-count illustration, not evidence of lower error or runtime.

| Question | Sources to compare | Main confound |
|---|---|---|
| How are filters learned? | Neocognitron; LeCun 1989; LeNet-5 | Separate self-organization, backpropagation, response tolerance, and label invariance. |
| Why did CNNs compete at scale? | Bag of Keypoints, ImageNet, AlexNet | Separate data, GPU, augmentation, optimization, and architecture; isolate effects only when an experiment does. |
| How did depth/cost change? | VGG, Inception, ResNet, DenseNet, MobileNet, EfficientNet | Compare signal paths, parameters, operations, latency, and measurement units. |
| When do alternatives help? | ViT, ConvNeXt, CLIP, DINOv2, and later work through the cutoff date | Separate architecture from pretraining method, data scale, and target-label use; verify 2025–2026 updates. |

### Four comparisons to reproduce from source tables

- **D3.1 Representation:** Bruna and Mallat §4.2 Table 4, same 60,000 MNIST training images and SVM family: pixel error 1.40% versus order-2 scattering 0.43%, a 0.97-point reduction. Check the 300-image exception, where order-1 scattering error is 8.0% versus 7.4% for windowed Fourier. Do not claim every transform helps at every sample size.
- **D3.2 Decision rule:** same table and normalization, hold order-2 scattering fixed. At 300 images, affine-model error minus SVM error is 4.70−5.60 = −0.90 points; at 60,000 it is 0.70−0.43 = +0.27. Rank changes; normalization also differs. Inspect 10k and 20k rows and do not infer an exact crossover.
- **D3.3 Architecture:** ResNet Table 2/Figure 4, ImageNet validation top-1 error with the same 10-crop evaluation. At 34 layers, plain 28.54% versus residual 25.03%, a 3.51-point difference. At 18 layers, difference is 0.06 points. Training-error curves inform optimization; one result does not establish repeatability.
- **D3.4 Training/evaluation:** keep results within each paper. ConvNeXt §2.1 reports ResNet-50 from 76.1% to 78.8% after training-recipe updates. DINOv2 Table 1, from reproduced to LayerScale + Stochastic Depth, k-NN goes 74.5% to 75.4%, while linear evaluation goes 83.2% to 82.0%. Multiple factors change; do not assign causality to one component or compare scores across papers.

Then inspect ViT scaling and recent work. Verify publication type and measurement boundaries, including real-device latency when making deployment claims. D3 must add an evidence row for each comparison or explicitly state why the evidence could not be obtained. For each limitation carried into D4, identify affected users and the outcome that is currently weak.

## 5. D4 · Find work that could invalidate each gap

Start with an anomaly, trade-off, or disagreement in D3. Record data, image group, conditions, comparator, and effect size. A future-work statement is only a lead until verified.

1. **D4.1:** Form a question: for which images, under what constraint, does replacing A with B change which metric relative to which baseline? State in advance what evidence would make the question unnecessary.
2. **D4.2:** Search algorithm names, aliases, datasets, metrics, and equivalent problems in adjacent fields. Read cited and citing papers, methods, tables, appendices, and code when available.
3. **D4.3:** Compare closest work in consistent columns. Mark each as solved, partly solved, conflicting, or underreported. For conflicting results, first inspect split, labels, training, and metric differences.
4. **D4.4:** Update searches through the cutoff date. For each candidate, complete a backward and forward pass from closest sources; repeat if a closer comparison appears. Stop when a pass adds no method or result that changes the decision. Record any access/time boundary.
5. **D4.5:** Retain only candidates supported by independent evidence, with a precisely stated unanswered part, measurable value, and available data. Count versions of one study once. If a result is missing only on one named dataset, explain why its properties could change the conclusion.

### Candidate used for initial gap search

DINOv2 Table 1 shows one training change moving k-NN by +0.9 points and linear evaluation by −1.2 points. This motivates, but does not establish, the question: if a team uses k-NN to choose a feature extractor and then trains a linear classifier, what accuracy is lost versus choosing directly with the linear classifier at the same label budget? A ranking reversal matters only if it changes the final choice and outcome.

Search transferability/model-selection regret, few-shot backbone selection, worst-class and worst-group selection, validation ties, small-group estimation, calibration under shift, and recent evaluators. Seek counterevidence: metrics may rank differently yet choose the same best model, and gaps may be smaller than sampling variability. A public model mismatch must be described as a generalization test, not an exact replication.

The initial exploratory D4 search seed was G2 (k-NN versus linear-probe feature selection). The later preliminary scan documents G1 (worst-class recall and validation ties) as the current candidate; G2 remains an alternative. This is a screening update, not an approved change to the project scope. See [the gap review](../topics/03_model_selection_and_research_gaps/gaps.md). D4 remains open. Search results are discovery leads, not proof of novelty.

### Candidate decision table

| Required answer | Passing evidence | If absent |
|---|---|---|
| Does the problem recur? | Independent source or independent recheck of same phenomenon | Keep as a single observation |
| What remains unanswered? | Closest work, exact pages/table, what it did, and consequential difference | Drop novelty if solved; defer if unreadable |
| Whose decision changes? | User/action and cost of wrong choice or benefit with a unit | Lower priority if it adds only a number |
| Can it be tested? | Data rights, labels, outputs, fair baseline, and feasible resources | Narrow or stop |

Compare all candidates against the same table. Transfer at most one to D5; explain why others are rejected or deferred. If none passes, return to the exact missing evidence in D2/D3.

## 6. D5 · Proposal before experiments

Create `topics/03_model_selection_and_research_gaps/proposal.md` for the selected direction. If none passes D4, record a stop decision and missing sources in `topics/03_model_selection_and_research_gaps/gaps.md`.

| Item | Approval condition |
|---|---|
| D5.1 · Question/value | Falsifiable hypothesis, beneficiary, minimum useful effect, and reason for its threshold |
| D5.2 · Data/resources | Rights, labels, costs, hardware, independent unit, source-based split before learned transforms, and untouched test set |
| D5.3 · Comparators | Simple baseline, closest prior method, component ablations, and exact fixed/budget/change terms |
| D5.4 · Analysis | One primary metric and direction, guardrail metrics, uncertainty, failed-run handling, and distinction between insufficient evidence and falsification |
| D5.5 · Reproducibility | Data/version, split, model, configuration, seeds, device, result storage, repetitions tied to variability and budget |

### Illustrative design only if feature-extractor selection passes D4

1. Use CIFAR-10 and CIFAR-100 as separate tasks with 5 and 20 labels/class as pilot budgets. Count labels used for configuration selection too. These are workload estimates, subject to access, pretraining overlap, and available hardware.
2. Prespecify three public feature extractors, versions, feature layers, and preprocessing. All selection rules use the same features, images, labels, and splits. For 5 labels/class, tentatively allocate 4 to fitting and 1 to selection; for 20, 16 and 4. Document selection-set noise.
3. A selects a feature extractor by k-NN; B uses a linear classifier on the same selection set; C is a prespecified fixed extractor. Lock tie rules, k, distance, normalization, and linear fitting before test access. Retrain the same linear classifier on all labels available for each selected extractor. Never use the test set to choose.
4. Per split, report test accuracy B minus A in percentage points (positive means A is worse), selection disagreement, selection time, feature extraction cost, and C. Two datasets × two label budgets × R splits gives 4R paired A/B comparisons, not 4R training runs. Choose R after pilot cost/variance review.
5. Prespecify a primary condition and useful effect δ before test access. Estimate a 95% paired interval over independent label resamples, conditional on the fixed test set. If the lower bound exceeds δ, evidence supports a meaningful loss in that condition; if the upper bound is below δ, the effect does not justify changing the selector on that criterion; if the interval crosses δ, the result is unresolved. Generalizing to new images also requires image-sampling uncertainty.

Before running, record candidate ID, weight source, primary condition, practical threshold, repetitions, compute cap, and stop rule. Mark unknowns explicitly. Do not present assumed values as confirmed. The decision is approve, request revision, or stop; no experimental result exists at planning stage.

## 7. Report and change control

D1 supplies scope, search method, and source inventory. D2–D3 supply history, comparisons, and limits; every report value must trace to an evidence row and source table. D4 supplies prior-art comparison and candidate rationale. D5 supplies a proposal only if the evidence gate passes. For approved scope changes, record date, reason, affected sections, and searches to rerun. D1/D2 were approved on 24 December 2026; preliminary gap search was requested. Current execution state belongs in [ROADMAP.md](ROADMAP.md).

## 8. Work allocation

[DELEGATES.md](DELEGATES.md) contains the proposed workload, priority matrix and [claim table](DELEGATES.md#3-claim-task). `tducn`, Tony, and Ân choose their own tasks. Use the following mapping to carry over the earlier A1–A8 draft. The board covers context and research gap discovery. Proposal development and final publication remain separate milestones.

| Plan milestone | Earlier draft | Board handoff |
| --- | --- | --- |
| D1–D2 context | Existing notes | C1–C3 extend the definition, capture history and transition to classification using the existing ledger. |
| D3 comparisons | A1–A3 | C4–C5 and R1–R2 cover the source tables in D3.1–D3.4, the sample-size exceptions, architecture and training confounds, and recent models. A second reader checks each calculation. |
| D4 evidence | A4–A5 | R3–R5 compare failure modes, search for prior solutions and audit data access. Apply the same criteria to new leads and existing candidates. For G1, check per-image predictions, IDs, labels and splits at the pinned VIBES revision. |
| D4 decision | A6 | R6 records the strongest counterargument, the reviewer's decision and any remaining disagreement. If no question passes, document the stop in the gap review. |
| Later deliverables | A7–A8 | Only a selected question can proceed to an approved D5 proposal. Integrate reviewed findings, including a stop decision, in the English LaTeX report with evidence links and check the compiled PDF. |

## Deviations

- 2026-12-24: D1/D2 approved; gap search authorized as preliminary research only. D3–D5 remain unapproved for full execution.
- 2026-12-24: drafted self-assignment for context and gap discovery in place of fixed roles. G2 was the initial search question. The preliminary review raised G1 as another lead after checking prior work. Candidate selection remains open.
- 2026-12-25: completed `S21–S26` primary-source audit and expanded-scope 2025–2026 image-classification screening (`G6`–`G8`), kept strictly separated in `topics/03_model_selection_and_research_gaps/gap-synthesis.md` Part B pending an explicit §7 scope decision (D3–D5 remain unapproved; D4.5 not passed). Reorganized management docs (`PLAN.md`, `ROADMAP.md`, `LAYOUT.md`, `DELEGATES.md`) into `.tmb/` and local personal snapshots into gitignored `tasks/`, requiring manual `roadmap_progress.py .tmb/ROADMAP.md` runs instead of root auto-hooks.
- 2026-12-27: completed `S27` arXiv primary-source verification pass (`P40-C1`–`P52-C1`, raising `notes/evidence.csv` to 63 verified rows): verified `D3.1`–`D3.4` primary source tables (`1203.1513`, `1512.03385`, `2201.03545`, `2304.07193`), audited `G6`/`G7`/`G4`/`G3` arXiv counterevidence (`SCRC`, `Kandinsky CP`, `CLIPTTA`, `TTABC`, `RCAP`, `2503.18258`, `2610.06846`, TMLR 2025 `2307.08187` & `2507.07780`), logged OpenReview-gated `O1` (`L-TTA`) and `O2` (`Certified Stopping`) in the inaccessible registry, synthesized four strictly tier-separated entry pathways in `topics/03_model_selection_and_research_gaps/research-pathways.md`, completed a 3-agent EGM Goldfish adversarial review, and authorized parallel English (`latex/main.tex`) + Vietnamese (`latex/main_vi.tex`) master report compilation. Human second-reader sign-off, §7 scope approval for Tier 2/3, D4.5 gate, and D5 experiment approval remain open (0 experiments executed).
- 2026-12-27 (Evening `S28`–`S29` & RQ-first restructure): completed `S28` OpenAlex/arXiv sweep (`P53-C1` official ICLR 2026 `L-TTA` resolving former `O1` for `G7`; `P54-C1` `arXiv:2612.32927`) and `S29` small-CNN feature-reuse / `LipCache` audit (`P55-C1` `LipCache`, `P56-C1` `CascadePerturb`, `P57-C1` `GATEKEEPER`, `P58-C1` `Model Stitching`, framing preliminary Tier-2 candidate `G9` requiring §7 approval), raising `notes/evidence.csv` to **69 verified rows** (`P01-C1`–`P58-C1`); compiled bilingual academic Research Gap Reports (`latex/research_gap_report_en.pdf` & `_vi.pdf`, 13 pp., 61 BibTeX entries); restructured `latex/main.tex` and `latex/main_vi.tex` into the RQ-first layout (25 pp. each); and documented the initial D5 rationale in root `D5_reason.md` plus local snapshot `tasks/task2712/`.
- 2026-12-28/29 (`S30` adversarial audit, `FINAL.md` hold verdict & full repo sync): integrated [FINAL.md](../FINAL.md) as the authoritative pre-`D4.5` adversarial handoff holding **G1** inside **D4** (not advancing to D5 pending target-regime `K <= 100` `A != B` recurrence check and human `L4` second-reader verification); logged `S30` 3-wave OpenAlex citation traversal (`970 -> 97` title-filtered IDs) plus `O3` (`Bitterwolf` OpenReview) in `logs/source-search-history.md`; expanded `notes/evidence.csv` to **81 verified rows** (`P01-C1`–`P70-C1`) adding `Zhang Boundary Mass`, `Marchenko & Somov`, `Liu`, `Nikolaou`, `ProME`, `CCDB`, `LaBonte`, `Narasimhan & Menon`, `CAPRA`/`Fisher-Glass`, `ImageNet-X`/`DS3Lab` public-prediction diagnostics, and `G9` cache mechanism differentiation (`DeepCache`/`Semantic Memory`/`RetrievalGuard`); patched verified errors in `P06-C1`, `P13-C1` (`balanced accuracy` `+0.9/+1.0 pp`), `P22-C1` (`Fanfei Li` / PMLR `li25aw`), `P32-C1` (Table 18), `P50-C1` (`v2`), and `latex/references.bib`; added the focused 5-item `L4` second-reader package in `.tmb/DELEGATES.md` §3.1; and synced all active Markdown docs and bilingual LaTeX PDFs (0 experiments executed; D4.5 & D5 remain open).
