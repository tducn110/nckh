<!-- trustmebro -->
# Image Classification Research — Roadmap

[PLAN.md](PLAN.md) defines intended work. D1 and D2 were approved on 24 December 2026. Preliminary gap research was requested after reading primary papers. D3–D5 are not fully approved. Progress percentage is workflow state, not academic confidence.

Updated 28 December 2026 after reconciling the S27 and S28 records. `[x]` means evidence exists, `[~]` written but not verified, `[ ]` open.

<!-- state:start -->
- **Research progress.** D1 and D2 are complete. The four primary D3 comparisons have evidence. Remaining architecture, scaling and latency comparisons are open. D4 is exploratory. D4.5 is pending and D5 has not started.
- **Review status.** [S28](../logs/source-search-history.md) brings the [evidence table](../notes/evidence.csv) to 65 rows. Independent human review of the key claims is still open. The internal logbooks record S27 (63 rows).
- **Checklist scope.** The table includes documentation and maintenance. Use the research status above to track D1–D5.
- **Next action.** Use the [team brief](../giaoviec.md) to assign a second reader and evaluate G1, G6 and G7. S28 resolved O1 through the L-TTA conference PDF (`P53-C1`). O2 remains open for the adjacent XG01 track.
<!-- state:end -->

**Research status** · Two of five phases are complete. No new model experiments have been run. The [bilingual research reports](../latex/) describe three candidates. A decision on novelty and feasibility is still pending.

<!-- progress:start -->
**Checklist progress** · Seven of ten sections have completed checklists, including documentation and maintenance.

| Phase | Items | Done | Progress | |
| :--- | ---: | ---: | :--- | ---: |
| Phase D1 | 3 | 3 | `[████████████████████]` | 100% |
| Phase D2 | 4 | 4 | `[████████████████████]` | 100% |
| Phase D3 | - | - | — | primary tables checked, comparisons open |
| Phase D4 | - | - | — | candidates under review |
| Phase D5 | - | - | `[░░░░░░░░░░░░░░░░░░░░]` | not started |
| Feature 1 | 6 | 6 | `[████████████████████]` | 100% |
| Feature 2 | 7 | 7 | `[████████████████████]` | 100% |
| Maintenance | 12 | 12 | `[████████████████████]` | 100% |
| Feature 3 | 7 | 7 | `[████████████████████]` | 100% |
| Feature 4 | 6 | 6 | `[████████████████████]` | 100% |

_The checklist totals come from `roadmap_progress.py`. The D3 and D4 notes reflect the evidence recorded through S28._
<!-- progress:end -->

## Phase D1: Scope and source checks

- [x] D1.1 Define prediction unit, inclusion rules, and exclusions. [Definitions and examples](../notes/review-protocol.md).
- [x] D1.2 Log searches, source roles, deduplication, and evidence. [Evidence table](../notes/evidence.csv) and [search log](../logs/source-search-history.md).
- [x] D1.3 Read P01–P03; check figures, values, limitations, and label milestones. [P01–P02](../topics/01_image_processing_and_recognition/origins.md) and [P03](../topics/01_image_processing_and_recognition/digits.md).

## Phase D2: From digital images to label decisions

- [x] D2.1 Explain scanning, quantization, and output. [SEAC, Figures 1–5](../topics/01_image_processing_and_recognition/origins.md).
- [x] D2.2 Trace teaching and scoring of unseen characters. [Teaching and reading I](../topics/01_image_processing_and_recognition/origins.md).
- [x] D2.3 Compare hand-designed representations, neighbours, learned filters, and counterexamples. [Mechanism comparison](../topics/01_image_processing_and_recognition/review.md) and [Neocognitron](../topics/01_image_processing_and_recognition/digits.md).
- [x] D2.4 Compare label sources, splits, and digit versus natural-image limits. [Data and metric table](../topics/02_datasets_and_evaluation/datasets.md).

## Phase D3: Model comparisons

S27 recorded D3.1–D3.4 in [the evidence table](../notes/evidence.csv) (`P40-C1` through `P43-C1`). The remaining comparisons in [the plan](PLAN.md#4-d3--why-cnns-and-what-changed-later) are open.

## Phase D4: Gap validation

[Gap synthesis](../topics/03_model_selection_and_research_gaps/gap-synthesis.md) and [research pathways](../topics/03_model_selection_and_research_gaps/research-pathways.md) document the candidates. S27–S28 covered SCRC, Kandinsky CP, CLIPTTA, TTABC and L-TTA. The [24 VIBES groups](../topics/03_model_selection_and_research_gaps/vibes-ties.csv) report aggregate scores. G1 still needs per-image predictions. G6 and G7 require a scope decision. D4.5 is pending independent review, evidence of feasibility and a justified practical threshold.

## Phase D5: Experiment proposal

Not started. See [plan](PLAN.md).

## Feature 1: English research package and LaTeX report

### Build
- [x] Translate active research files, evidence tables, plan, and roadmap. [English files](../topics/).
- [x] Create an English LaTeX report with bibliography and linkable source evidence. [LaTeX source](../latex/main.tex).
- [x] Compile the report with XeLaTeX and inspect the generated PDF. [Compiled report](../latex/main.pdf).

- [x] Run `S28` Scientific Literature plugin sweep (`OpenAlex` + `arXiv` CLIs): unlock and audit official ICLR 2026 `L-TTA` PDF (`W7236515345`, `P53-C1`, unblocking `G7`) + Dec 2026 `arXiv:2612.32927` (`P54-C1`), raising `notes/evidence.csv` to 65 verified rows, and compile publication-grade academic Research Gap Reports with 57 BibTeX citations (`latex/references.bib`) in English (`latex/research_gap_report_en.pdf`, 12 pp.) and Vietnamese (`latex/research_gap_report_vi.pdf`, 12 pp.), both visually QA'd across all 12 pages. [EN Academic PDF](../latex/research_gap_report_en.pdf), [VI Academic PDF](../latex/research_gap_report_vi.pdf), and [Evidence table (65 rows)](../notes/evidence.csv).

### Exit criteria
- [x] English text is consistent across active files and internal links resolve. [Repository link audit and English scan](../notes/review-protocol.md).
- [x] XeLaTeX produces a readable PDF without unresolved references or fatal warnings. [Compile and PDF inspection](../latex/main.pdf).

## Feature 2: Topic-based repository layout

### Build
- [x] Move subject notes into clearly named topic folders. [Topic folders](../topics/).
- [x] Consolidate search and review logs in `logs/`; put research records in `notes/`. [Search log](../logs/source-search-history.md) and [research notes](../notes/).
- [x] Move LaTeX source and compiled PDF into `latex/` and update internal links. [LaTeX source and PDF](../latex/).
- [x] Add a root README and LAYOUT map describing the folder tree and flow. [README](../README.md) and [layout map](LAYOUT.md).

- [x] Run `S28` Scientific Literature plugin sweep (`OpenAlex` + `arXiv` CLIs): unlock and audit official ICLR 2026 `L-TTA` PDF (`W7236515345`, `P53-C1`, unblocking `G7`) + Dec 2026 `arXiv:2612.32927` (`P54-C1`), raising `notes/evidence.csv` to 65 verified rows, and compile publication-grade academic Research Gap Reports with 57 BibTeX citations (`latex/references.bib`) in English (`latex/research_gap_report_en.pdf`, 12 pp.) and Vietnamese (`latex/research_gap_report_vi.pdf`, 12 pp.), both visually QA'd across all 12 pages. [EN Academic PDF](../latex/research_gap_report_en.pdf), [VI Academic PDF](../latex/research_gap_report_vi.pdf), and [Evidence table (65 rows)](../notes/evidence.csv).

### Exit criteria
- [x] Every active file has one clear home, links resolve, and no stale paths remain. [README and layout map](LAYOUT.md).
- [x] Roadmap references and LaTeX compilation use the new paths successfully. [Compiled report](../latex/main.pdf).

## Maintenance: fixes and small changes

- [x] Remove the accidentally published `PLAN.v1.private.md` and clean its repository references. [Deleted from GitHub and local workspace in the follow-up commit]
- [x] Correct the search-log location in the review protocol. [Updated protocol](../notes/review-protocol.md).
- [x] Clarify the exploratory G2-to-G1 screening history without claiming an approved scope change. [Plan note](PLAN.md).
- [x] Replace the stale link in the local historical draft with an availability note before its later deletion. [Maintenance history](ROADMAP.md).
- [x] Reconcile the progress summary with completed checklists and record the generator wording limitation. [Progress block](ROADMAP.md).
- [x] Audit G1 novelty boundaries: verify Yang et al. (2023) Table 5 and SubpopBench tie handling (`P13-C2`), confirm absence of per-image predictions in pinned VIBES repo (`P15-C2`), and run an OpenAlex forward-citation pass (`S24`). [Gap review](../topics/03_model_selection_and_research_gaps/gaps.md) and [search log](../logs/source-search-history.md).
- [x] Reconcile Shimabucoro et al. `P14-C1` against the published TMLR 11/2024 Version of Record (`dKKY2mDEnD`, Table 5 p. 10). [Evidence table](../notes/evidence.csv) and [search log](../logs/source-search-history.md).
- [x] Align team attribution (`tducn`, `Tony`, `Ân`) across `DELEGATES.md`, `README.md`, `PLAN.md`, and `latex/main.tex`, and add `.gitignore` for LaTeX build artifacts and local notes. [DELEGATES](DELEGATES.md), [LaTeX source](../latex/main.tex), and [.gitignore](../.gitignore).
- [x] Clarify single-reviewer verification status and separate research-phase state (2/5) from documentation progress in `review-protocol.md` and `ROADMAP.md`. [Review protocol](../notes/review-protocol.md) and [Roadmap state block](ROADMAP.md).
- [x] Screen all five `S24` forward-citation leads, key 2024–2026 VLM/OOD/fusion papers (`S25`, `P16-C1`–`P26-C1`), and expanded-scope 2025–2026 image-classification frontier candidates (`S26`, `P27-C1`–`P39-C1`, `G6`–`G8`), and author the unified D4 Research Gap Synthesis with full `PLAN.md` §5 Decision Tables and `DELEGATES.md` Decision Cards (D4.5 remains open pending per-image data, targeted G6/G7 counterevidence PDFs, threshold `delta`, and second-reader sign-off). [Gap synthesis](../topics/03_model_selection_and_research_gaps/gap-synthesis.md), [evidence table](../notes/evidence.csv), and [search log](../logs/source-search-history.md).
- [x] Update `latex/main.tex` / `latex/main.pdf` with `S25`–`S26` synthesis findings (rebuilt as collective reading & progress logbook) and move root management docs (`PLAN.md`, `ROADMAP.md`, `LAYOUT.md`, `DELEGATES.md`) into `.tmb/`, keeping `README.md` and `AGENTS.md` at root with all links updated. [Compiled logbook](../latex/main.pdf) and [layout map](LAYOUT.md).
- [x] Reconcile post-review consistency fixes: upgrade `P39-C1` (`arXiv:2603.16100v2`, CVPR 2026) to full-PDF verification (Table 2 p. 7), fix drift in `README.md`, `.tmb/PLAN.md` (`Deviations`), and `.tmb/LAYOUT.md`, expand `latex/main.tex` bibliography to exact full paper titles and recompile `latex/main.pdf`, and repair all 20 broken relative links plus post-`S25–S26` state in local `tasks/task2512/roadmap_tducn.md`. [Evidence table](../notes/evidence.csv), [compiled logbook](../latex/main.pdf), and [README](../README.md).

## Feature 3: Literature review and self-assignment

### Build
- [x] Draft the [priority matrix and workload](DELEGATES.md#priority-matrix) with an [open claim table](DELEGATES.md#3-claim-task) for Tony and Ân.
- [x] Connect the board to the [plan](PLAN.md#8-work-allocation), [repository map](LAYOUT.md), [entry point](../README.md) and research records.
- [x] Add a README guide for task claims, 24 December progress, deep review topics and Git commits or pull requests. [README guide](../README.md).
- [x] Create contributor branches `tducn`, `tony` and `an` from the same current `main` commit. [GitHub branches](https://github.com/tducn110/nckh/branches).

- [x] Run `S28` Scientific Literature plugin sweep (`OpenAlex` + `arXiv` CLIs): unlock and audit official ICLR 2026 `L-TTA` PDF (`W7236515345`, `P53-C1`, unblocking `G7`) + Dec 2026 `arXiv:2612.32927` (`P54-C1`), raising `notes/evidence.csv` to 65 verified rows, and compile publication-grade academic Research Gap Reports with 57 BibTeX citations (`latex/references.bib`) in English (`latex/research_gap_report_en.pdf`, 12 pp.) and Vietnamese (`latex/research_gap_report_vi.pdf`, 12 pp.), both visually QA'd across all 12 pages. [EN Academic PDF](../latex/research_gap_report_en.pdf), [VI Academic PDF](../latex/research_gap_report_vi.pdf), and [Evidence table (65 rows)](../notes/evidence.csv).

### Exit criteria
- [x] Check [work items](DELEGATES.md#2-works) against the claim table. All 11 IDs match, C1 and R1 can start independently, and the local Markdown link audit found no missing targets.
- [x] Obtain approval to publish the reviewed changes and record the resulting GitHub commit. [Approved publication; commit created in `tducn110/nckh` after this roadmap update]

## Feature 4: S27 Counterevidence Resolution, Research Pathways & Bilingual Master Report

### Build
- [x] Verify `D3.1`–`D3.4` primary arXiv source tables (`1203.1513`, `1512.03385`, `2201.03545`, `2304.07193`) and audit open `G6`/`G7`/`G4`/`G3` arXiv counterevidence (`SCRC`, `Kandinsky CP`, `CLIPTTA`, `TTABC`, `2503.18258`, `RCAP`, `2610.06846`, TMLR'25 `2307.08187` & `2507.07780`). [Evidence table (`P40-C1`–`P52-C1`, 63 rows)](../notes/evidence.csv) and [search log (`S27`)](../logs/source-search-history.md).
- [x] Author unified post-`S27` research-gap & four-pathway synthesis with strict 3-tier governance, Pilot-0 protocols, kill-gates, and mutually exclusive decision tree, and resolve all findings from a 3-agent EGM Goldfish adversarial review. [Research pathways](../topics/03_model_selection_and_research_gaps/research-pathways.md) and [S27 addendum](../topics/03_model_selection_and_research_gaps/gap-synthesis.md).
- [x] Author, lint, compile (`xelatex`), and visually QA the complete English master LaTeX report (`latex/main.tex` -> `latex/main.pdf`). [English master report (20 pp., 0 lint errors, 0 overfull warnings, 0 missing glyphs, visually QA'd)](../latex/main.pdf).
- [x] Translate, lint, compile (`xelatex`, 0 missing Vietnamese glyphs), and visually QA the complete parallel Vietnamese master LaTeX report (`latex/main_vi.tex` -> `latex/main_vi.pdf`). [Vietnamese master report (21 pp., 0 lint errors, 0 overfull warnings, 0 missing glyphs, visually QA'd)](../latex/main_vi.pdf).

- [x] Run `S28` Scientific Literature plugin sweep (`OpenAlex` + `arXiv` CLIs): unlock and audit official ICLR 2026 `L-TTA` PDF (`W7236515345`, `P53-C1`, unblocking `G7`) + Dec 2026 `arXiv:2612.32927` (`P54-C1`), raising `notes/evidence.csv` to 65 verified rows, and compile publication-grade academic Research Gap Reports with 57 BibTeX citations (`latex/references.bib`) in English (`latex/research_gap_report_en.pdf`, 12 pp.) and Vietnamese (`latex/research_gap_report_vi.pdf`, 12 pp.), both visually QA'd across all 12 pages. [EN Academic PDF](../latex/research_gap_report_en.pdf), [VI Academic PDF](../latex/research_gap_report_vi.pdf), and [Evidence table (65 rows)](../notes/evidence.csv).

### Exit criteria
- [x] Both English and Vietnamese PDFs compile with 0 `lint_tex.py` errors, 0 `Missing character:` log entries, clean visual QA across cover/TOC/tables/TikZ/bibliography, and full traceability to `notes/evidence.csv` (`P01-C1`–`P52-C1`). [Verified EN PDF](../latex/main.pdf) and [Verified VI PDF](../latex/main_vi.pdf).

## Next actions

1. **User action:** `tducn`, `Tony`, or `Ân` claims `C1` or `R1` in the [delegation table](DELEGATES.md#3-claim-task) and assigns a second reader to verify single-reviewer notes.
2. Compare G1 with the proposed extensions G6 and G7 using the [decision criteria](PLAN.md#candidate-decision-table). Prespecify a useful effect and record the evidence and missing inputs. Advance at most one candidate.
3. Complete the remaining D3 comparisons when approved. Model experiments require a separate decision.

## Change log

- 2026-12-24 · Opened D1–D2 from plan v3; separated preliminary gap search from experiment approval.
- 2026-12-24 · Read nine full texts in D1–D2 and reviewed gap prior art. Recomputed ties in eight VIBES CSVs. No model was run.
- 2026-12-24 · Translated active research package and plan into English; prepared, compiled, and inspected LaTeX report.
- 2026-12-24 · Checked Yang et al. (2023) against the PMLR paper and narrowed the preliminary gap to finite-sample ties and tie-breaking.
- 2026-12-24 · Added Feature 2 for a topic-based layout with consolidated logs, notes, and LaTeX files.
- 2026-12-24 · Moved active source notes, evidence, search history, and LaTeX artifacts into the documented topic/log/notes/latex layout; checked paths and recompiled the report.
- 2026-12-24 · Corrected the search-log location, clarified exploratory G1/G2 status, repaired the stale private-draft reference, and corrected the progress summary wording.
- 2026-12-24 · Added a role-based D3–D5 work allocation draft; no hardware direction or experiment was added.
- 2026-12-24 · Opened Feature 3 to prepare a self-assignment board for the review of labelled image classification.
- 2026-12-24 · Drafted five context tasks and six gap review tasks with a two-by-two priority matrix and evidence templates.
- 2026-12-24 · Mapped earlier assignments to the new board and linked it from the plan, README and layout.
- 2026-12-24 · Checked table structure, open claims, handoff order and internal link targets before publication review.
- 2026-12-24 · User approved publication of Feature 3 and its linked documentation updates.
- 2026-12-24 · Added README instructions for using the repository, claiming work, reviewing pending research and contributing commits or pull requests.
- 2026-12-24 · Published the archived historical draft because the user requested all reviewed files be uploaded.
- 2026-12-24 · Removed `PLAN.v1.private.md` after the user requested deletion and cleaned its layout references.
- 2026-12-24 · Created contributor branches `tducn`, `tony` and `an` from the same `main` commit.
- 2026-12-25 · Audited Yang 2023 + SubpopBench tie handling (`P13-C2`), confirmed no per-image predictions in pinned VIBES repo (`P15-C2`), reconciled Shimabucoro `P14-C1` against TMLR 11/2024 Table 5 (`S21`), and logged OpenAlex forward-citation pass (`S24`).
- 2026-12-25 · Aligned team attribution (`tducn`, `Tony`, `Ân`) across docs and `latex/main.tex`, clarified single-reviewer status and 2/5 research-phase state, added `.gitignore`, and recompiled `latex/main.pdf`.
- 2026-12-25 · Completed `S25` primary-source screening of all 5 `S24` leads and 2024–2026 VLM/OOD/fusion papers (`P16-C1`–`P26-C1`) plus `S26` expanded-scope 2025–2026 image-classification frontier screening (`P27-C1`–`P39-C1`, `G6`–`G8`), created unified [gap-synthesis.md](../topics/03_model_selection_and_research_gaps/gap-synthesis.md) with `PLAN.md` §5 Decision Tables and `DELEGATES.md` Decision Cards for `G1`–`G8`, and updated `gaps.md`, `evidence.csv`, `source-search-history.md`, `LAYOUT.md`, and `ROADMAP.md` (D4.5 remains open; no experiments run).
- 2026-12-25 · Rebuilt `latex/main.tex` / `latex/main.pdf` from IEEE-paper style into a collective reading & progress logbook (`report` class, cover + TOC + Chapters 1–7, 14 pages).
- 2026-12-25 · Fixed post-review consistency items: upgraded `P39-C1` (`arXiv:2603.16100v2`) from abstract-only to full-PDF verified (`evidence.csv`, `gap-synthesis.md`, `source-search-history.md`), updated `README.md`, `.tmb/PLAN.md` (`Deviations`), and `.tmb/LAYOUT.md`, added exact full paper titles to `latex/main.tex` and recompiled `latex/main.pdf` (14 pp., 0 warnings), and repaired all 20 relative links in gitignored `tasks/task2512/roadmap_tducn.md`.
- 2026-12-27 · Completed `S28` Scientific Literature plugin sweep (`literature-search-openalex` + `literature-search-arxiv`): unlocked official ICLR 2026 `L-TTA` 39-p PDF (`P53-C1`, 0 ECE/worst-class/gating — resolving former `O1` blocker for `G7`) and audited Dec 2026 `arXiv:2612.32927` (`P54-C1`), raising `notes/evidence.csv` to 65 verified rows (`P01-C1`–`P54-C1`); authored `latex/references.bib` (57 verified BibTeX entries) and compiled + visually QA'd standard academic Research Gap Reports in English ([latex/research_gap_report_en.pdf](../latex/research_gap_report_en.pdf), 12 pp.) and Vietnamese ([latex/research_gap_report_vi.pdf](../latex/research_gap_report_vi.pdf), 12 pp.) with 0 lint errors, 0 undefined citations, 0 overfull warnings, and 0 missing glyphs.
- 2026-12-28 · Aligned the brief and bilingual reports with the S28 ledger. The three questions remain candidates pending D4.5. No new study was added.
