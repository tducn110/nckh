<!-- trustmebro -->
# Project layout

Map of the research artifacts: where they live, what they contain, and how they connect. Keep this file aligned with folder changes.

Last updated: 2026-12-29 (Synced entire active repository to post-`S30` / `FINAL.md` state: 81 verified rows `P01-C1`–`P70-C1` in `notes/evidence.csv`, `OR1`–`S30` + `O2`/`O3` in `logs/source-search-history.md`, 72 verified BibTeX entries in `latex/references.bib`, focused 5-item `L4` package in `.tmb/DELEGATES.md` §3.1, and all 4 recompiled & visually QA'd LaTeX PDFs at exact 25 pp. / 14 pp.).

## Overview

This repository reviews image classification from sensing and early pattern recognition through convolutional models, then screens candidate research gaps. The flow is `PLAN.md` → topic notes and evidence → consolidated search log and gap review → LaTeX report; `ROADMAP.md` records completed and pending work.

## Folder tree

```text
nckh/
├── README.md                       Entry point and folder guide
├── FINAL.md                        Authoritative post-`S30` (28 Dec) pre-`D4.5` adversarial audit & handoff decision (holds `G1` in `D4` pending target-regime `A != B` check & `L4`)
├── READING.md                      Guided reading order linking every active & local repo document with role explanations (53 files)
├── AGENTS.md                       Workspace rules auto-loaded by agents (English reading, terminology, explanations)
├── D5_reason.md                    Pre-`S30` (27 Dec) D5 rationale, `Rule E` motivation & `TAO.md` 2-question mapping (superseded on `D4.5` gate readiness by `FINAL.md`)
├── .gitignore                      Excludes LaTeX build artifacts and local `tasks/` snapshots
├── tasks/                          Gitignored local dated snapshots (`taskDDMM/`, incl. `task2712/`); see `tasks/README.md`
├── .tmb/                           TrustMeBro management and planning docs
│   ├── PLAN.md                     Approved scope and intended research phases
│   ├── ROADMAP.md                  Execution state and evidence-backed checklist
│   ├── DELEGATES.md                Context and gap review tasks, priorities and claims
│   └── LAYOUT.md                   Ownership map for this repository
├── topics/
│   ├── 01_image_processing_and_recognition/
│   │   ├── origins.md              Kirsch scanner and Bledsoe–Browning labelled recognition
│   │   ├── digits.md               Fukushima and LeCun primary-source notes
│   │   └── review.md               D1–D2 narrative synthesis
│   ├── 02_datasets_and_evaluation/
│   │   └── datasets.md             Datasets, labels, splits, metrics, and limits
│   └── 03_model_selection_and_research_gaps/
│       ├── research-pathways.md    Post-S30 unified gap synthesis, full `G1`–`G9` audit, 5 Pilot-0 pathways & EGM review
│       ├── gap-synthesis.md        D4 gap synthesis, decision tables, decision cards & S27–S30 addenda
│       ├── gaps.md                 Prior art, preliminary G1, falsification design
│       └── vibes-ties.csv          Recomputed aggregate VIBES tie groups
├── notes/
│   ├── review-protocol.md          Scope, inclusion rules, reading ledger, search method
│   ├── verification-audit.md       L1–L4 novelty verification ladder & automated PDF/number/synonym audit results
│   └── evidence.csv                Claim-level source, location, result, and limitation (81 rows, `P01-C1`–`P70-C1`)
├── logs/
│   └── source-search-history.md    Consolidated OR, SD, SC, and S1–S30 query history
└── latex/
    ├── references.bib              Verified BibTeX database (72 entries, 1957–2026)
    ├── research_gap_report_en.tex  Standard academic Research Gap Report (English)
    ├── research_gap_report_en.pdf  Compiled English academic PDF (14 pp., 72 BibTeX, synced `S30`, incl. `G9`)
    ├── research_gap_report_vi.tex  Standard academic Research Gap Report (Vietnamese)
    ├── research_gap_report_vi.pdf  Compiled Vietnamese academic PDF (14 pp., 72 BibTeX, synced `S30`, incl. `G9`)
    ├── main.tex                    RQ-first internal progress logbook (English)
    ├── main.pdf                    English logbook XeLaTeX output (25 pp., synced `S30`, visually QA'd)
    ├── main_vi.tex                 RQ-first internal progress logbook (Vietnamese)
    ├── main_vi.pdf                 Vietnamese logbook XeLaTeX output (25 pp., synced `S30`, visually QA'd)
    ├── TAO.md                      Personal self-review notes on research questions & gap phrasing
    └── REVIEW_TAO.md               Audit comparing `TAO.md` against all 6 prior RQ clusters & search methodology
```

## Components

| Component | Path | Does | Depends on |
| :--- | :--- | :--- | :--- |
| Project intent | `.tmb/PLAN.md` | Defines phase scope and decision gates | User-approved research scope |
| Project state | `.tmb/ROADMAP.md` | Tracks evidence-backed completion and next actions | PLAN and artifact evidence |
| Team assignments | `.tmb/DELEGATES.md` | Records who claims and reviews each handoff | PLAN, search log, topic notes and evidence rows |
| Historical mechanisms | `topics/01_image_processing_and_recognition/` | Explains scanning, labelled recognition, and digit models | Primary sources recorded in `notes/evidence.csv` |
| Data and evaluation | `topics/02_datasets_and_evaluation/datasets.md` | Defines what benchmark results can and cannot be compared | Primary papers and evidence table |
| Gap review | `topics/03_model_selection_and_research_gaps/` | Compares closest prior work and records exploratory calculations | Logs, evidence table, and VIBES CSV inputs |
| Search and evidence records | `logs/`, `notes/` | Preserve retrieval history, method, and claim traceability | Search activity and source papers |
| Academic Gap Report (EN & VI) | `latex/research_gap_report_en.pdf`, `latex/research_gap_report_vi.pdf`, `latex/references.bib` | Publication-grade academic Research Gap report with 72 BibTeX citations (14 pp. each, EN + VI, synced `S30`, incl. `G9`) | Evidence ledger (`P01`–`P70`), OpenAlex/arXiv sweeps |
| Guided reading map | `READING.md` | Orders and explains every active repository file and local snapshot (53 files) from Stage 0 to Stage 7 | All active repo docs, PDFs, and `tasks/` snapshots |
| Pre-D4.5 adversarial handoff | `FINAL.md` | **Authoritative current D4 gate assessment (post-`S30`, 28 Dec):** audits `P50 v2`, `P13` balanced acc, `Zhang`/`Marchenko`, `ImageNet-X` DP (`P68-C1`), and holds `G1` in `D4` pending target-regime `A != B` & `L4` | `evidence.csv` (`P01`–`P70`), `source-search-history.md` (`OR1`–`S30`), public prediction repos |
| D5 selection rationale (historical `S29`) | `D5_reason.md` | Preserves `S29` D5 recommendation framing, `Rule E` design, and 1-to-1 `TAO.md` two-question mapping (deferring `D4.5` gate verdict to `FINAL.md`) | `research-pathways.md`, `gap-synthesis.md`, `evidence.csv`, `latex/TAO.md` |
| Internal Logbook (EN & VI) | `latex/main.tex`, `latex/main.pdf`, `latex/main_vi.tex`, `latex/main_vi.pdf` | RQ-first collective internal progress logbook & governance ledger (25 pp. each, EN + VI) | Topic notes, pathways synthesis, and evidence records |

**Flows**
- Literature review: search log → source note → evidence row → topic synthesis → gap review.
- Report build: `cd latex && latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex` → `latex/main.pdf`.
- Roadmap progress: `python3 /home/pro/.gemini/config/plugins/trustmebro/scripts/roadmap_progress.py .tmb/ROADMAP.md` (manual run required because `ROADMAP.md` lives inside `.tmb/` rather than root).

## Database

No database. CSV files are static research records, not an application data store.

## Logic

- **Source inclusion and claim handling**: prediction unit, inclusion rules, and distinction between reported, recalculated, and interpreted values → `notes/review-protocol.md`.
- **Candidate-gap & pathway decision**: prior-art comparison, D4 decision table, decision cards, Pilot-0 protocols, and EGM audit → `topics/03_model_selection_and_research_gaps/research-pathways.md`, `gap-synthesis.md`, and `gaps.md`.
- **Progress state**: evidence-linked completion and next action order → `.tmb/ROADMAP.md`.
