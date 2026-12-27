<!-- trustmebro -->
# Project layout

Map of the research artifacts: where they live, what they contain, and how they connect. Keep this file aligned with folder changes.

Last updated: 2026-12-27 (S27–S28 D3/counterevidence & OpenAlex/arXiv audits, research-pathways.md, EGM Goldfish review, bilingual academic Research Gap Reports + BibTeX, and EN+VI logbooks).

## Overview

This repository reviews image classification from sensing and early pattern recognition through convolutional models, then screens candidate research gaps. The flow is `PLAN.md` → topic notes and evidence → consolidated search log and gap review → LaTeX report; `ROADMAP.md` records completed and pending work.

## Folder tree

```text
nckh/
├── README.md                       Entry point and folder guide
├── AGENTS.md                       Workspace rules auto-loaded by agents (English reading, terminology, explanations)
├── .gitignore                      Excludes LaTeX build artifacts and local `tasks/` snapshots
├── tasks/                          Gitignored local dated snapshots (`taskDDMM/`); see `tasks/README.md`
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
│       ├── research-pathways.md    Post-S27 unified gap synthesis, 4 Pilot-0 entry pathways & EGM review
│       ├── gap-synthesis.md        D4 gap synthesis, decision tables, decision cards & S27 addendum
│       ├── gaps.md                 Prior art, preliminary G1, falsification design
│       └── vibes-ties.csv          Recomputed aggregate VIBES tie groups
├── notes/
│   ├── review-protocol.md          Scope, inclusion rules, reading ledger, search method
│   └── evidence.csv                Claim-level source, location, result, and limitation (65 rows)
├── logs/
│   └── source-search-history.md    Consolidated OR, SD, SC, and S1–S28 query history
└── latex/
    ├── references.bib              Verified BibTeX database (57 entries, 1957–2026)
    ├── research_gap_report_en.tex  Standard academic Research Gap Report (English)
    ├── research_gap_report_en.pdf  Compiled English academic PDF (12 pp., BibTeX)
    ├── research_gap_report_vi.tex  Standard academic Research Gap Report (Vietnamese)
    ├── research_gap_report_vi.pdf  Compiled Vietnamese academic PDF (12 pp., BibTeX)
    ├── main.tex                    Collective internal progress logbook (English)
    ├── main.pdf                    English logbook XeLaTeX output (20 pp.)
    ├── main_vi.tex                 Collective internal progress logbook (Vietnamese)
    └── main_vi.pdf                 Vietnamese logbook XeLaTeX output (21 pp.)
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
| Academic Gap Report (EN & VI) | `latex/research_gap_report_en.pdf`, `latex/research_gap_report_vi.pdf`, `latex/references.bib` | Publication-grade academic Research Gap report with 57 BibTeX citations (EN + VI) | Evidence ledger (`P01`–`P54`), OpenAlex/arXiv sweeps |
| Internal Logbook (EN & VI) | `latex/main.tex`, `latex/main.pdf`, `latex/main_vi.tex`, `latex/main_vi.pdf` | Collective internal progress logbook & governance ledger | Topic notes, pathways synthesis, and evidence records |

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
