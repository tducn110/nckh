# Image Classification Research

This repository reviews labelled image recognition and classification from image capture through processing methods, CNNs and later pipelines. Its main purpose is to build context and identify a research gap that can be supported by prior work and tested with evidence.

## Current snapshot on branch `tducn`

- **GitHub branch:** [`tducn`](https://github.com/tducn110/nckh/tree/tducn) (commit `31b2ff0`, pushed 27 December 2026; 1 commit ahead of `main` at `c920054`, awaiting PR review).
- **Primary deliverables on `tducn`:**
  - **Authoritative Pre-`D4.5` Adversarial Audit & Handoff (post-`S30`, 28 Dec 2026):** [FINAL.md](FINAL.md) — audits `P50 v2`, `P13` balanced-accuracy baseline (`+0.9/+1.0 pp`), `Zhang Boundary Mass` (`2611.11525`), `Marchenko & Somov` (`2611.40858`), and exact `ImageNet-X` bitmask DP (`P68-C1`), establishing the current gate verdict: **keep `G1` #1 in `D4` (do not advance to `D5` until target-regime `A != B` recurrence and human `L4` second-reader review are verified)**.
  - **D5 Rationale & `TAO.md` RQ Mapping (`S29` baseline):** [D5_reason.md](D5_reason.md) (maps both `TAO.md` questions into `G1` + `Rule E`, compares `G1`–`G9`, and defers `D4.5` gate readiness to [FINAL.md](FINAL.md)).
  - **Academic Research Gap Reports (BibTeX, 72 entries, synced `S30`):** [English PDF](latex/research_gap_report_en.pdf) ([source](latex/research_gap_report_en.tex), 14 pp.) | [Vietnamese PDF](latex/research_gap_report_vi.pdf) ([source](latex/research_gap_report_vi.tex), 14 pp.) | [references.bib](latex/references.bib)
  - **RQ-First Internal Progress Logbooks (synced `S30` & `FINAL.md`, 1-to-1 bilingual):** [English PDF](latex/main.pdf) ([source](latex/main.tex), 25 pp.) | [Vietnamese PDF](latex/main_vi.pdf) ([source](latex/main_vi.tex), 25 pp.) — 1 broad Scoping Question (Ch. 1), per-chapter guiding questions with Topic 1 ordered `P01 -> P02 -> P04b/P04 -> P03` (Ch. 3), 5 self-contained `RQ -> Prior Work -> Gap -> Pilot-0` candidate blocks (`G1`, `G6`, `G7`, `G9`, `XG01`, Ch. 5), full sequential `G1`–`G9`/`H1`–`H2`/`XG01`–`XG05` audit table & D5 single-RQ transition template (Ch. 6).
  - **Evidence & Synthesis:** [evidence.csv](notes/evidence.csv) (**81 verified rows**, `P01-C1`–`P70-C1`), [source-search-history.md](logs/source-search-history.md) (`OR1`–`S30`), [research-pathways.md](topics/03_model_selection_and_research_gaps/research-pathways.md), [gap-synthesis.md](topics/03_model_selection_and_research_gaps/gap-synthesis.md)
- **Open Candidate Research Gaps summarized in `tducn` (0 GPU experiments executed; post-`S30` status):**
  1. **Gap 1 — Model Selection (`G1`, Tier-1 #1 — Held in `D4` per [FINAL.md](FINAL.md)):** finite-sample discrete validation ties / `W = 0` collapse (`P68-C1`) vs. tail-quantile (`Rule D`), continuous worst-class loss (`Rule E` / `E_S` within `S`), and compute-bounded CV for frozen pretrained vision backbones under scarce per-class labels ($m_{\text{val}} \in \{2,4,8\}$), narrowed against `S30` partial precedents (`P13` balanced acc, `P50 v2`, `P59`–`P67`).
  2. **Gap 2 — Selective Decision & Safety (`G6`, Tier-2 #1):** joint control of class/group selective abstention disparity and label-scarce class-tail conformal coverage ($m_{\text{cal}} \le 5$) in shifted/adapted VLMs (`CLIP`, `OpenCLIP`, `SigLIP`).
  3. **Gap 3 — Inference-Time Adaptation (`G7`, Tier-2 Co-#1 — Narrowed post-L2):** unlabeled model-level *Adapt-vs-Keep-vs-Reset* gating with `ECE` and single worst-class / bottom-5% recall guardrails on mixed streams across `CLIP` and `SigLIP` (`P54-C1` already adds per-class EMA rate gating & `MinR`).
  4. **Gap 4 (Preliminary post-`S29`/`S30`) — Certified Small-CNN Feature Reuse (`G9`, Tier-2 Prelim.):** class-conditional radius tightening & `MainNet`-agreement filtering for small 1-Lipschitz CNN semantic caching (`LipCache`-style) under shift & $K=50$–$100$ vs `Gatekeeper` cascades (`P55-C1`–`P58-C1`; `P70-C1` differentiates `DeepCache`/`Semantic Memory`/`RetrievalGuard` mechanisms; full counterevidence, EGM & §7 sign-off remain open).
  - Adjacent Tier-3 track: memory-constrained $k$-NN compression & active verification (still awaiting audit of OpenReview-gated ICLR 2027 *Certified Stopping*, `O2`).

## Start here

1. Follow the full guided reading order in [READING.md](READING.md) (Stages 0–6, linking every repository file and local snapshot with explanations) and read [DELEGATES.md](.tmb/DELEGATES.md).
2. Read the relevant source note before claiming a related review task.
3. Claim a task in the [claim table](.tmb/DELEGATES.md#3-claim-task).
4. Record search queries in the search log and checked claims in the evidence table.
5. Hand off a linked result for the other reviewer to check.

The task table is a proposal. Each collaborator chooses their own open task. The task owner records evidence and marks work **Review**. The other reviewer checks it against the completion criterion and source, then marks it **Done** or records what needs fixing. Use **Blocked** only with a short explanation and the missing dependency.

## Claiming a task

In the GitHub copy of `.tmb/DELEGATES.md`, edit one open row. Add your name under **Owner**, the date under **Claimed on**, and a reviewer if agreed. Change **State** from Open to Claimed. Leave tasks already claimed by someone else alone.

When work starts, set the state to **In progress**. When ready for checking, set it to **Review** and link the source location, evidence ID, search record or output in the last column. The reviewer updates the row to **Done** after checking the handoff. If you cannot continue, set **Blocked** and explain why, or return it to **Open** with a handoff note.

Do not claim that a research gap is novel from an abstract or one paper's future-work section. Use the review steps and decision card in `.tmb/DELEGATES.md`. Keep G1–G8 as candidates until prior-art checks and D4.5 gates support a decision (see [gap-synthesis.md](topics/03_model_selection_and_research_gaps/gap-synthesis.md)).

## What was completed on 24 December 2026

- **D1 · Scope and source checks:** defined the single-image, single-label review unit; recorded the search and evidence method; read the initial paper set.
- **D2 · From digital images to label decisions:** documented early scanning, processing, labelled recognition, learned digit models, datasets and evaluation limits.
- Translated the active research package into English, compiled the LaTeX report, and organized notes, logs and report files by topic.
- Ran a preliminary search for research gaps. The review narrowed G1 to worst-class recall and validation ties as a candidate, and kept G2 as another lead. Neither is a confirmed gap. No new model experiment was run.
- Created DELEGATES.md as a proposed work board. Tasks remain unclaimed until `tducn`, Tony, or Ân edits the claim table.

## What was completed on 25 December 2026

- Completed primary-source audits `S21–S26` in [source-search-history.md](logs/source-search-history.md) and expanded [evidence.csv](notes/evidence.csv) to **49 verified rows** (`P01-C1`–`P39-C1`), including reconciling Shimabucoro et al. TMLR 11/2024 (`P14-C1`), auditing `SubpopBench` tie handling (`P13-C2`), and confirming pinned `VIBES` (`6e350f0`) stores 0 per-image predictions (`P15-C2`).
- Created the unified D4 synthesis in [gap-synthesis.md](topics/03_model_selection_and_research_gaps/gap-synthesis.md), separating **Part A** (current repository scope: `G1`–`G5`, `H1`–`H2`) from **Part B** (expanded 2025–2026 scope strictly within image processing and classification: `G6`–`G8`), with `PLAN.md` §5 Decision Tables and `DELEGATES.md` Decision Cards.
- Moved management docs (`PLAN.md`, `ROADMAP.md`, `LAYOUT.md`, `DELEGATES.md`) into `.tmb/`, added workspace [AGENTS.md](AGENTS.md), and rebuilt [latex/main.pdf](latex/main.pdf) as a collective reading and progress logbook.
- **Research status:** 2/5 research phases complete (`D1–D2`), single-reviewer status, **D4.5 NOT passed**, and 0 model experiments executed.

## What was completed on 27 December 2026

- Completed primary-source arXiv verification pass `S27`, OpenAlex + arXiv sweep `S28`, and small-CNN feature-reuse / `LipCache` audit `S29` in [source-search-history.md](logs/source-search-history.md), expanding [evidence.csv](notes/evidence.csv) to **69 verified rows** (`P01-C1`–`P58-C1`): verified all four `D3.1`–`D3.4` primary tables (`1203.1513`, `1512.03385`, `2201.03545`, `2304.07193`), audited `G6`/`G7`/`G4`/`G3` counterevidence PDFs (`SCRC`, `Kandinsky CP`, `CLIPTTA`, `TTABC`, `2503.18258`, `RCAP`, `2610.06846`, TMLR 2025 `2307.08187` & `2507.07780`), unlocked and full-PDF audited ICLR 2026 `L-TTA` (`P53-C1`, unblocking Gap 3 / `G7`) and Dec 2026 `arXiv:2612.32927` (`P54-C1`), and audited `LipCache` (`P55-C1`), `CascadePerturb` (`P56-C1`), `GATEKEEPER` (`P57-C1`), and `Model Stitching` (`P58-C1`) to frame preliminary Tier-2 candidate `G9`. OpenReview-gated ICLR 2027 *Certified Stopping* (`O2`) remains open for the adjacent Tier-3 $k$-NN track.
- Created [research-pathways.md](topics/03_model_selection_and_research_gaps/research-pathways.md) uniting all 16 candidates (`G1`–`G9`, `H1`–`H2`, `XG01`–`XG05`) across 3 strict governance tiers with five falsifiable Pilot-0 entry pathways and a mutually exclusive decision tree (`G1`/`G6`/`G7`/`XG01` hardened via a 3-agent EGM Goldfish adversarial review; `G9` added post-`S29` as preliminary Tier 2).
- Authored, compiled, and visually QA'd publication-grade bilingual academic Research Gap Reports with verified BibTeX ([latex/references.bib](latex/references.bib), 61 entries): [latex/research_gap_report_en.pdf](latex/research_gap_report_en.pdf) (13 pp.) and [latex/research_gap_report_vi.pdf](latex/research_gap_report_vi.pdf) (13 pp.).
- Restructured and recompiled the parallel internal progress logbooks ([latex/main.pdf](latex/main.pdf) and [latex/main_vi.pdf](latex/main_vi.pdf)) into the **RQ-first architecture** synced through `S29` (69 rows): 1 broad Scoping Question (Ch. 1), per-chapter guiding questions with Topic 1 ordered `P01 -> P02 -> P04b/P04 -> P03` (Ch. 3), 5 self-contained `RQ -> Prior Work -> Gap -> Pilot-0` candidate blocks (`G1`, `G6`, `G7`, `G9`, `XG01`, Ch. 5), full sequential `G1`–`G9`/`H1`–`H2`/`XG01`–`XG05` audit table & D5 single-RQ template (Ch. 6) — all passing `lint_tex.py` with `0` errors/warnings, `0` overfull hboxes, `0` missing glyphs, and visual QA.
- Authored [D5_reason.md](D5_reason.md) (recommending `G1` as #1 D5 direction aligning with both `TAO.md` questions, `G6` as Tier-2 alternative, honestly assessing `G9` `LipCache`-style feasibility, explaining `G2`–`G5`/`G8` filtering, method value, and prior-art status) and recorded the complete daily wrap-up in local `tasks/task2712/README.md`. Human second-reader sign-off, §7 scope approval for Tier 2/3, D4.5 gate, and D5 experiment approval remain open (0 experiments executed).

## What was completed on 28–29 December 2026

- Integrated the post-`S30` adversarial audit and pre-`D4.5` handoff in [FINAL.md](FINAL.md), logging the 3-wave OpenAlex citation traversal (`970` unique IDs $\to$ `97` title-filtered IDs), new `G1` comparators (`Zhang Boundary Mass` `2611.11525v1`, `Marchenko & Somov` `2611.40858v1`, `Liu` `2609.39934v2`, `Nikolaou` `2612.00586v1`, `ProME` `2608.13190v1`, `CCDB` `2504.17314v3`, `LaBonte` NeurIPS'24, `Narasimhan & Menon` NeurIPS'21, `CAPRA`, `Fisher-Glass`), `G9` cache mechanism checks (`DeepCache`, `Semantic Memory`, `RetrievalGuard`), and exact `ImageNet-X`/`DS3Lab` public-prediction diagnostics (`P59-C1`–`P70-C1`, expanding [evidence.csv](notes/evidence.csv) to **81 verified rows** and [source-search-history.md](logs/source-search-history.md) through `S30`, with `O2` and `O3` in the inaccessible registry).
- Synchronized every active living document (`research-pathways.md`, `gap-synthesis.md` §6.6, `gaps.md`, `D5_reason.md`, `READING.md`, `notes/verification-audit.md` §5, `PLAN1.md`, `latex/REVIEW_TAO.md`, `.tmb/PLAN.md`, `.tmb/LAYOUT.md`, `.tmb/ROADMAP.md`, `.tmb/DELEGATES.md` §3.1) to the post-`S30` state, expanded [references.bib](latex/references.bib) to **72 verified BibTeX entries**, and recompiled & visually QA'd all four LaTeX PDFs (`main.pdf`/`main_vi.pdf`: 25 pp.; `research_gap_report_en.pdf`/`research_gap_report_vi.pdf`: 14 pp.; 0 lint/log/BibTeX warnings). Historical dated snapshots (`tasks/task2512/`–`task2712/`, `ytd.md`) remain untouched; 0 GPU/CPU experiments run and `L4` remains open.

See the evidence-backed state in [ROADMAP.md](.tmb/ROADMAP.md). Completion of D1 and D2 describes work recorded in this repository. It does not mean D3–D5 are complete.

## Needs deeper review

1. **D3 · Model comparisons:** all four primary tables (`D3.1`–`D3.4`: `1203.1513`, `1512.03385`, `2201.03545`, `2304.07193`) were verified in `S27`; independent second-reader checking and recent CNN/non-CNN coverage through the chosen cutoff remain open.
2. **D4 · Research gaps:** `S25–S30` screening is synthesized in [FINAL.md](FINAL.md) (authoritative pre-`D4.5` hold assessment), [gap-synthesis.md](topics/03_model_selection_and_research_gaps/gap-synthesis.md), [research-pathways.md](topics/03_model_selection_and_research_gaps/research-pathways.md), and [latex/research_gap_report_en.pdf](latex/research_gap_report_en.pdf). Complete the focused 5-item `L4` second-reader package in [.tmb/DELEGATES.md §3.1](.tmb/DELEGATES.md#31-focused-l4-second-reader-package-for-g1-pre-d45-gate), verify target-regime `K <= 100` `A != B` recurrence (if keeping `G1`) or approve §7 expansion (`G6`/`G7`/`G9`), and lock practical thresholds `delta`/`epsilon` before D5.
3. **G1 data constraint (`P15-C2`, audited):** pinned `VIBES` (`6e350f0`) stores **0 per-image predictions** (only 8 aggregate CSVs with `n_replicates=1` and 2 HDF5 split-index files; regenerating the 1,322-model pool needs `>1 TB`). Testing `G1` requires generating compact frozen-split per-image predictions after team approval.
4. **Research value and feasibility:** identify who would use a result, what decision would change, what effect would be useful, and whether data and resources can measure it.
5. **Scope discussion:** agree how broadly the review covers 2D and 3D images, image formation, capture devices and practical tasks. Keep detection, segmentation and multi-label classification distinct when their units or metrics differ.

Questions for the next discussion:

- Which image tasks and real applications should the review include?
- How much history is needed to explain the transition from image processing to labelled classification and CNN pipelines?
- Which evidence would make a candidate gap valuable enough to study?
- Can the team access the required full texts, datasets, labels and per-image predictions?
- Who will own and independently review each claimed task?

## Repository map

- [FINAL.md](FINAL.md) owns the current post-`S30` pre-`D4.5` adversarial audit and gate decision (holding `G1` in `D4` pending target-regime `A != B` verification & `L4` human second-reader sign-off).
- [READING.md](READING.md) provides the complete guided reading order (Stages 0–7, 53 files) linking every active repository file and local snapshot with explanations.
- [AGENTS.md](AGENTS.md) holds workspace rules auto-loaded by agents (English reading, terminology, explanation style).
- [D5_reason.md](D5_reason.md) preserves the `S29` D5 rationale, `Rule E` design, sequential `G1`–`G9` overview, and 1-to-1 `TAO.md` two-question mapping (deferring `D4.5` readiness to [FINAL.md](FINAL.md)).
- [DELEGATES.md](.tmb/DELEGATES.md) contains the proposed workload, priority matrix, evidence templates and claim table.
- [PLAN.md](.tmb/PLAN.md) defines research phases and decision gates.
- [ROADMAP.md](.tmb/ROADMAP.md) tracks completion and evidence.
- [Topic 1](topics/01_image_processing_and_recognition/) contains early image processing, recognition and digit models.
- [Topic 2](topics/02_datasets_and_evaluation/) covers datasets, labels, splits, metrics and limits.
- [Topic 3](topics/03_model_selection_and_research_gaps/) contains [research-pathways.md](topics/03_model_selection_and_research_gaps/research-pathways.md), [gap-synthesis.md](topics/03_model_selection_and_research_gaps/gap-synthesis.md), exploratory [gaps.md](topics/03_model_selection_and_research_gaps/gaps.md), and [vibes-ties.csv](topics/03_model_selection_and_research_gaps/vibes-ties.csv).
- [Search log](logs/source-search-history.md) records query and retrieval history (`OR1`–`S30`).
- [Evidence table](notes/evidence.csv) links checked claims (`P01-C1`–`P70-C1`, 81 rows) to locations in sources.
- [Review protocol](notes/review-protocol.md) defines scope and source checks.
- [LaTeX reports](latex/) contain the bilingual academic Research Gap Reports ([research_gap_report_en.tex](latex/research_gap_report_en.tex) / `research_gap_report_en.pdf`, [research_gap_report_vi.tex](latex/research_gap_report_vi.tex) / `research_gap_report_vi.pdf`, [references.bib](latex/references.bib)) and parallel internal progress logbooks ([main.tex](latex/main.tex) / `main.pdf`, [main_vi.tex](latex/main_vi.tex) / `main_vi.pdf`).
- [LAYOUT.md](.tmb/LAYOUT.md) maps artifact ownership and project flow.
- [.gitignore](.gitignore) excludes local-only items not pushed to GitHub (`tasks/`, `daily.md`, `ytd.md`, `.licenses/`, `.aws/`, `.agents/`, `.codex/`, and LaTeX build artifacts).

## Commit and pull request

Use a branch for a change so the team can review it before it reaches main.

~~~bash
git switch main
git pull --ff-only
git switch -c docs/short-change-name
# edit the relevant files
git status --short
git diff --check
git diff -- README.md
git add README.md
git commit -m "docs: describe research workflow"
git push -u origin docs/short-change-name
~~~

Replace the example branch name and commit message with a short description of your change. If you changed other files, inspect and stage those specific paths too. Do not stage local credentials, raw restricted data or unrelated changes.

Then open the repository on GitHub, choose **Compare & pull request** for the branch, and describe:

- what changed and why
- which task IDs it completes
- source links, evidence IDs and checks performed
- what still needs review

Request a review from the other task owner. Merge only after review and any required checks pass. For Markdown-only changes, check links and rendered tables. For LaTeX changes, compile and inspect the PDF. Avoid committing directly to main unless the team has explicitly chosen that workflow.
