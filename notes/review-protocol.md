# D1 · Scope and review protocol

24 December 2026 · [Synthesis](../topics/01_image_processing_and_recognition/review.md) · [Evidence table](evidence.csv) · [Gap review](../topics/03_model_selection_and_research_gaps/gaps.md)

## D1.1 · Unit of prediction

A case is a static image x with a prespecified boundary and one target label y from a defined set of C classes. The system returns one predicted label. Error on a fixed set is the number of incorrect predictions divided by the number of valid labelled images. If abstention is allowed, report both automatic coverage and error among accepted cases. Where several images come from one person, scene, or object, split by source before learning transformations and check duplicates and augmented copies. This is an analysis criterion, not an assumption that every historical study met it.

| Example | Decision | Reason |
|---|---|---|
| One cropped digit, choose 0–9 | Include | One output is scored per image |
| An image contains a person and a phone; the dataset defines phone as the target | Include with a caveat | The answer depends on the priority convention and may contain confounding cues |
| List every object, draw boxes, or assign a class to each pixel | Exclude from the comparison table | Output space and scoring unit differ |
| Count regions, cluster, or match two objects | Retain for historical explanation when useful | No single target label per image is specified |
| Multiple binary decisions scored by ROC | Report separately | AUC is not multiclass accuracy |

## D1.2 · Search, selection, and checks

The review is mechanism-led: digitization, labelled pattern learning, nearest neighbours, hierarchical learning, hand-designed features, and image-resource construction. Sources are traced through authors, institutional copies, DOI, venue, and arXiv. Keep a source when it explains a transition or supplies a relevant comparison. Separate descriptions, mathematical results, demonstrations, and independent test measurements. Compare only under specified common conditions; do not pool results across image sets.

1. Match title, authors, year, archive, and original venue. Multiple URLs for one work receive one ID. P04b and P04 are separate texts with overlapping examples; repeated figures are not independent evidence.
2. Read page by page, including relevant figure captions and tables. Trace each conclusion to inputs, labels, data, model, comparator, and denominator. Unknown fields remain unknown. A mathematical paper need not use image data.
3. Record one row per checked claim in [evidence.csv](evidence.csv). Distinguish printed values, recalculations, and interpretation. Multiple rows under one ID do not increase the work count. Markdown source notes explain the rows.
4. Keep dictionary context in the history of P02 but exclude it from isolated-character comparisons. Retain [SIFT](https://www.cs.ubc.ca/~lowe/papers/ijcv04.pdf) as a feature-description and matching reference. Do not use near-duplicate detection to rank multiclass classifiers. Medium is discovery material, not numerical evidence.
5. Search both supporting and challenging terms for gaps. Mark sources read only in part. Leave unresolved questions open. This is a selective review, not a two-reviewer systematic review or a complete PRISMA accounting.

## D1.3 · Reading ledger

| Sources | Full text read | Checked content |
|---|---:|---|
| [P01, P02](../topics/01_image_processing_and_recognition/origins.md) | 9 + 8 pages | Digitization, image algorithms, memory, counterexample, and grouping comparison |
| [P03, P04b, P04](../topics/01_image_processing_and_recognition/digits.md) | 11 + 3 + 10 pages | Postal digits, self-organizing network, connections and parameters, errors and rejection |
| [P05–P08](../topics/02_datasets_and_evaluation/datasets.md) | 7 + 16 + 8 + 47 pages | Theory, confusion matrix, labels, and data splits |

**Nine versions, 119 pages**, including appendices in those copies. P04a is available only as a citation. The Japanese 1979 journal article full text remains inaccessible and is not counted. Gap-search extensions were read for relevant sections and are outside the nine-paper count. This is not a complete inventory of publications from 1950–2026.

## Review verification status

- **Screening and synthesis mode:** single-reviewer selective review (24 December 2026), not a two-reviewer PRISMA systematic review. Independent second-reader verification for all active claims is tracked through [DELEGATES.md](../.tmb/DELEGATES.md).
- **25 December 2026 audit pass (`S21–S24`):** verified `P13-C1/C2` against the 40-page Yang et al. (2023) PMLR PDF and `SubpopBench` `model_selection.py`; reconciled `P14-C1` against the published Shimabucoro et al. (TMLR 11/2024) Version of Record; audited the pinned VIBES git tree (`P15-C2`); and logged a first OpenAlex forward-citation pass. Second-reader sign-off remains open.

Historical search logs are consolidated in [the source-search history](../logs/source-search-history.md), including OR1–OR3, SD1–SD7, and SC1–SC4. If an initial result count was not preserved, it remains unknown rather than being inferred as zero. Search-result counts and works read are different quantities.

## Search history

The discovery queries and retrieval notes for this source are consolidated in the [search log](../logs/source-search-history.md).
