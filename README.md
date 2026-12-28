# Image Classification Research

This repository reviews labelled image recognition and classification from image capture through processing methods, CNNs and later pipelines. Its main purpose is to build context and identify a research gap that can be supported by prior work and tested with evidence.

## Review for 29 December 2026

Start with the [team brief in Vietnamese](giaoviec.md) and the updated [Vietnamese](latex/research_gap_report_vi.pdf) or [English](latex/research_gap_report_en.pdf) report. Gap 1, Gap 2 and Gap 3 in the reports correspond to `G1`, `G6` and `G7`. All three remain candidates. Independent review and the D4.5 decision are pending. No new model experiments have been run.

The [search log](logs/source-search-history.md) and [evidence table](notes/evidence.csv) cover S28 with 65 evidence rows. The internal logbooks `main.pdf` and `main_vi.pdf` are S27 snapshots. S28 resolved the L-TTA access issue (O1) through the conference PDF. O2 is still open for the separate k-NN track.

## Start here

1. Read this guide and [DELEGATES.md](.tmb/DELEGATES.md).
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

- Completed primary-source arXiv verification pass `S27` and OpenAlex + arXiv verification sweep `S28` in [source-search-history.md](logs/source-search-history.md), expanding [evidence.csv](notes/evidence.csv) to **65 verified rows** (`P01-C1`–`P54-C1`): verified all four `D3.1`–`D3.4` primary tables (`1203.1513`, `1512.03385`, `2201.03545`, `2304.07193`), audited `G6`/`G7`/`G4`/`G3` counterevidence PDFs (`SCRC`, `Kandinsky CP`, `CLIPTTA`, `TTABC`, `2503.18258`, `RCAP`, `2610.06846`, TMLR 2025 `2307.08187` & `2507.07780`), unlocked and full-PDF audited ICLR 2026 `L-TTA` (`P53-C1`, unblocking Gap 3 / `G7`), and audited Dec 2026 `arXiv:2612.32927` (`P54-C1`). OpenReview-gated ICLR 2027 *Certified Stopping* (`O2`) remains open for the adjacent Tier-3 $k$-NN track.
- Created [research-pathways.md](topics/03_model_selection_and_research_gaps/research-pathways.md) uniting all 15 candidates (`G1`–`G8`, `H1`–`H2`, `XG01`–`XG05`) across 3 strict governance tiers with four falsifiable Pilot-0 entry pathways and a mutually exclusive decision tree, audited and hardened via an independent 3-agent EGM Goldfish adversarial review.
- Authored, compiled, and visually QA'd publication-grade bilingual academic Research Gap Reports with verified BibTeX ([latex/references.bib](latex/references.bib), 57 entries): [latex/research_gap_report_en.pdf](latex/research_gap_report_en.pdf) (12 pp.) and [latex/research_gap_report_vi.pdf](latex/research_gap_report_vi.pdf) (12 pp.), alongside parallel internal progress logbooks ([latex/main.pdf](latex/main.pdf), 20 pp., and [latex/main_vi.pdf](latex/main_vi.pdf), 21 pp.) — all with `0` lint errors, `0` undefined citations, `0` overfull warnings (`>15pt`), and `0` missing glyphs. Human second-reader sign-off, §7 scope approval for Tier 2/3, D4.5 gate, and D5 experiment approval remain open (0 experiments executed).

See the evidence-backed state in [ROADMAP.md](.tmb/ROADMAP.md). Completion of D1 and D2 describes work recorded in this repository. It does not mean D3–D5 are complete.

## Needs deeper review

1. **D3 · Model comparisons.** S27 checked the four primary comparisons (`P40-C1` to `P43-C1`). Review the remaining architecture, scaling and device latency comparisons, then independently check the sample-size exceptions, normalization differences and evaluation protocols.
2. **D4 · Research gaps.** Compare [the three candidates](topics/03_model_selection_and_research_gaps/research-pathways.md) against their closest prior work. S27 and S28 recorded first readings of SCRC, Kandinsky CP, CLIPTTA, TTABC, L-TTA and the logit standardization preprint. A second reader should verify the claims and the team should justify a minimum useful effect before advancing at most one candidate. G6 and G7 also need a scope decision.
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

- [AGENTS.md](AGENTS.md) holds workspace rules auto-loaded by agents (English reading, terminology, explanation style).
- [DELEGATES.md](.tmb/DELEGATES.md) contains the proposed workload, priority matrix, evidence templates and claim table.
- [PLAN.md](.tmb/PLAN.md) defines research phases and decision gates.
- [ROADMAP.md](.tmb/ROADMAP.md) tracks completion and evidence.
- [Topic 1](topics/01_image_processing_and_recognition/) contains early image processing, recognition and digit models.
- [Topic 2](topics/02_datasets_and_evaluation/) covers datasets, labels, splits, metrics and limits.
- [Topic 3](topics/03_model_selection_and_research_gaps/) contains [research-pathways.md](topics/03_model_selection_and_research_gaps/research-pathways.md), [gap-synthesis.md](topics/03_model_selection_and_research_gaps/gap-synthesis.md), exploratory [gaps.md](topics/03_model_selection_and_research_gaps/gaps.md), and [vibes-ties.csv](topics/03_model_selection_and_research_gaps/vibes-ties.csv).
- [Search log](logs/source-search-history.md) records query and retrieval history (`OR1`–`S28`).
- [Evidence table](notes/evidence.csv) links checked claims (`P01-C1`–`P54-C1`, 65 rows) to locations in sources.
- [Review protocol](notes/review-protocol.md) defines scope and source checks.
- [LaTeX reports](latex/) contain the bilingual academic Research Gap Reports ([research_gap_report_en.tex](latex/research_gap_report_en.tex) / `research_gap_report_en.pdf`, [research_gap_report_vi.tex](latex/research_gap_report_vi.tex) / `research_gap_report_vi.pdf`, [references.bib](latex/references.bib)) and parallel internal progress logbooks ([main.tex](latex/main.tex) / `main.pdf`, [main_vi.tex](latex/main_vi.tex) / `main_vi.pdf`).
- [LAYOUT.md](.tmb/LAYOUT.md) maps artifact ownership and project flow.
- The [24 December exploratory scan](https://github.com/tducn110/nckh/blob/c9200549f6b7eca26266bc115bf2179ef7a9c820/research/image-classification-research-gap-scan.md) is available in the repository history. Its earlier candidate labels differ from those in the current synthesis.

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
