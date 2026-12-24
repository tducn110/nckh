<!-- trustmebro -->
# Project layout

Map of the research artifacts: where they live, what they contain, and how they connect. Keep this file aligned with folder changes.

Last updated: 2026-12-24 (Feature 3).

## Overview

This repository reviews image classification from sensing and early pattern recognition through convolutional models, then screens candidate research gaps. The flow is `PLAN.md` → topic notes and evidence → consolidated search log and gap review → LaTeX report; `ROADMAP.md` records completed and pending work.

## Folder tree

```text
nckh/
├── PLAN.md                         Approved scope and intended research phases
├── PLAN.v1.private.md              Archived historical draft, not active scope
├── ROADMAP.md                      Execution state and evidence-backed checklist
├── DELEGATES.md                    Context and gap review tasks, priorities and claims
├── README.md                       Entry point and folder guide
├── LAYOUT.md                       Ownership map for this repository
├── topics/
│   ├── 01_image_processing_and_recognition/
│   │   ├── origins.md              Kirsch scanner and Bledsoe–Browning labelled recognition
│   │   ├── digits.md               Fukushima and LeCun primary-source notes
│   │   └── review.md               D1–D2 narrative synthesis
│   ├── 02_datasets_and_evaluation/
│   │   └── datasets.md             Datasets, labels, splits, metrics, and limits
│   └── 03_model_selection_and_research_gaps/
│       ├── gaps.md                 Prior art, preliminary G1, falsification design
│       └── vibes-ties.csv          Recomputed aggregate VIBES tie groups
├── notes/
│   ├── review-protocol.md          Scope, inclusion rules, reading ledger, search method
│   └── evidence.csv                Claim-level source, location, result, and limitation
├── logs/
│   └── source-search-history.md    Consolidated OR, SD, SC, and S query history
└── latex/
    ├── main.tex                    English report source and bibliography
    └── main.pdf                    XeLaTeX output
```

## Components

| Component | Path | Does | Depends on |
| :--- | :--- | :--- | :--- |
| Project intent | `PLAN.md` | Defines phase scope and decision gates | User-approved research scope |
| Project state | `ROADMAP.md` | Tracks evidence-backed completion and next actions | PLAN and artifact evidence |
| Team assignments | `DELEGATES.md` | Records who claims and reviews each handoff | PLAN, search log, topic notes and evidence rows |
| Historical mechanisms | `topics/01_image_processing_and_recognition/` | Explains scanning, labelled recognition, and digit models | Primary sources recorded in `notes/evidence.csv` |
| Data and evaluation | `topics/02_datasets_and_evaluation/datasets.md` | Defines what benchmark results can and cannot be compared | Primary papers and evidence table |
| Gap review | `topics/03_model_selection_and_research_gaps/` | Compares closest prior work and records exploratory calculations | Logs, evidence table, and VIBES CSV inputs |
| Search and evidence records | `logs/`, `notes/` | Preserve retrieval history, method, and claim traceability | Search activity and source papers |
| Report | `latex/main.tex`, `latex/main.pdf` | Presents the English synthesis and bibliography | Topic notes and evidence records |

**Flows**
- Literature review: search log → source note → evidence row → topic synthesis → gap review.
- Report build: `cd latex && latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex` → `latex/main.pdf`.

## Database

No database. CSV files are static research records, not an application data store.

## Logic

- **Source inclusion and claim handling**: prediction unit, inclusion rules, and distinction between reported, recalculated, and interpreted values → `notes/review-protocol.md`.
- **Candidate-gap decision**: prior-art comparison and falsification criteria → `topics/03_model_selection_and_research_gaps/gaps.md`.
- **Progress state**: evidence-linked completion and next action order → `ROADMAP.md`.
