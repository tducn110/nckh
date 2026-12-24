# Image Classification Research

This repository reviews labelled image recognition and classification from image capture through processing methods, CNNs and later pipelines. Its main purpose is to build context and identify a research gap that can be supported by prior work and tested with evidence.

## Start here

1. Read this guide and [DELEGATES.md](DELEGATES.md).
2. Read the relevant source note before claiming a related review task.
3. Claim a task in the [claim table](DELEGATES.md#3-claim-task).
4. Record search queries in the search log and checked claims in the evidence table.
5. Hand off a linked result for the other reviewer to check.

The task table is a proposal. Each collaborator chooses their own open task. The task owner records evidence and marks work **Review**. The other reviewer checks it against the completion criterion and source, then marks it **Done** or records what needs fixing. Use **Blocked** only with a short explanation and the missing dependency.

## Claiming a task

In the GitHub copy of DELEGATES.md, edit one open row. Add your name under **Owner**, the date under **Claimed on**, and a reviewer if agreed. Change **State** from Open to Claimed. Leave tasks already claimed by someone else alone.

When work starts, set the state to **In progress**. When ready for checking, set it to **Review** and link the source location, evidence ID, search record or output in the last column. The reviewer updates the row to **Done** after checking the handoff. If you cannot continue, set **Blocked** and explain why, or return it to **Open** with a handoff note.

Do not claim that a research gap is novel from an abstract or one paper's future-work section. Use the review steps and decision card in DELEGATES.md. Keep G1 and G2 as candidates until the prior-art checks support a decision.

## What was completed on 24 December 2026

- **D1 · Scope and source checks:** defined the single-image, single-label review unit; recorded the search and evidence method; read the initial paper set.
- **D2 · From digital images to label decisions:** documented early scanning, processing, labelled recognition, learned digit models, datasets and evaluation limits.
- Translated the active research package into English, compiled the LaTeX report, and organized notes, logs and report files by topic.
- Ran a preliminary search for research gaps. The review narrowed G1 to worst-class recall and validation ties as a candidate, and kept G2 as another lead. Neither is a confirmed gap. No new model experiment was run.
- Created DELEGATES.md as a proposed work board. Tasks remain unclaimed until Tony or Ân edits the claim table.

See the evidence-backed state in [ROADMAP.md](ROADMAP.md). Completion of D1 and D2 describes work recorded in this repository. It does not mean D3–D5 are complete.

## Needs deeper review

1. **D3 · Model comparisons:** check the four planned comparisons against their original tables, including sample-size exceptions, normalization differences, evaluation protocols and training changes. Review whether recent CNN and non-CNN papers through the chosen cutoff support the historical account.
2. **D4 · Research gaps:** finish backward and forward citation tracing for the closest papers. Compare G1 and G2 against the same task, data, validation budget, metric and decision criteria. Look for work that would show either candidate is already answered.
3. **G1 data check:** determine whether per-image predictions, labels, image IDs and splits are available at the pinned VIBES revision. Aggregate accuracy cannot establish worst-class recall.
4. **Research value and feasibility:** identify who would use a result, what decision would change, what effect would be useful, and whether data and resources can measure it.
5. **Scope discussion:** agree how broadly the review covers 2D and 3D images, image formation, capture devices and practical tasks. Keep detection, segmentation and multi-label classification distinct when their units or metrics differ.

Questions for the next discussion:

- Which image tasks and real applications should the review include?
- How much history is needed to explain the transition from image processing to labelled classification and CNN pipelines?
- Which evidence would make a candidate gap valuable enough to study?
- Can the team access the required full texts, datasets, labels and per-image predictions?
- Who will own and independently review each claimed task?

## Repository map

- [DELEGATES.md](DELEGATES.md) contains the proposed workload, priority matrix, evidence templates and claim table.
- [PLAN.md](PLAN.md) defines research phases and decision gates.
- [ROADMAP.md](ROADMAP.md) tracks completion and evidence.
- [Topic 1](topics/01_image_processing_and_recognition/) contains early image processing, recognition and digit models.
- [Topic 2](topics/02_datasets_and_evaluation/) covers datasets, labels, splits, metrics and limits.
- [Topic 3](topics/03_model_selection_and_research_gaps/) contains exploratory gap candidates and VIBES aggregate tie data.
- [Search log](logs/source-search-history.md) records query and retrieval history.
- [Evidence table](notes/evidence.csv) links checked claims to locations in sources.
- [Review protocol](notes/review-protocol.md) defines scope and source checks.
- [LaTeX report](latex/main.tex) is the report source. The compiled PDF is latex/main.pdf.
- [LAYOUT.md](LAYOUT.md) maps artifact ownership and project flow.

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
