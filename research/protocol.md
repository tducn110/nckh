# D1 · Scope, review protocol, and search log

24 December 2026 · [Synthesis](review.md) · [Evidence table](evidence.csv) · [Gap review](gaps.md)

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
| [P01, P02](origins.md) | 9 + 8 pages | Digitization, image algorithms, memory, counterexample, and grouping comparison |
| [P03, P04b, P04](digits.md) | 11 + 3 + 10 pages | Postal digits, self-organizing network, connections and parameters, errors and rejection |
| [P05–P08](datasets.md) | 7 + 16 + 8 + 47 pages | Theory, confusion matrix, labels, and data splits |

**Nine versions, 119 pages**, including appendices in those copies. P04a is available only as a citation. The Japanese 1979 journal article full text remains inaccessible and is not counted. Gap-search extensions were read for relevant sections and are outside the nine-paper count. This is not a complete inventory of publications from 1950–2026.

Historical search logs are at the ends of source notes: OR1–OR3, SD1–SD7, and SC1–SC4. If an initial result count was not preserved, it remains unknown rather than being inferred as zero. Search-result counts and works read are different quantities.

## Searches for the closest gap-related work

The searches below used default ranking and no year filter. The last column is the number of result-title rows with an identifiable URL in tool output before deduplication; it may include multiple snippets for one work. It is not a database result count or a count of papers read. Academic searches used an index that searches paper text. Original sources for claims used in [the comparison](gaps.md) were reopened.

| ID | Channel | Exact query | Leads |
|---|---|---|---:|
| S1 | Web | `vision "linear probing" kNN ranking disagreements evaluation metrics self supervised model selection ranking "k-NN" vision` | 19 |
| S2 | Web | `transferability estimation model selection regret image classification kNN few-shot benchmark models labels budget transfer learning` | 21 |
| S3 | Academic search | `"model selection" "linear probe" transferability ranking kNN budget image classification regret` | 12 |
| S4 | Academic search | `"LAION-C" calibration corruption expected calibration error vision models` | 12 |
| S5 | Web | `"backbone selection" few-shot classification labeled samples model selection CVPR 2026 vision foundation model ranking` | 10 |
| S6 | Web | `"worst-class" "model selection" validation few labels recall selection image classification worst group accuracy label-efficient model selection class-wise` | 18 |
| S7 | Academic search | `"transferability" "worst-class" few shot backbone selection worst class performance labels minority classes selection` | 12 |
| S8 | Web | `"model selection" "worst-group" few labels validation active model selection worst-group accuracy confidence intervals unobserved group validation` | 20 |
| S9 | Web | `"VIBES" "backbone" selection low data regimes "Guerin" 2026 nearest centroid few shot regret transferability dataset specific selection` | 9 |
| S10 | Web | `"Which Model to Transfer" few shot "regret" kNN linear probing selection top 1 transferability regret 2026 budget validation images` | 10 |
| S11 | Web | `"worst-class accuracy" "model selection" small validation sets uncertainty few-shots shrinkage image classification confidence bound` | 12 |
| S12 | Web | `"few-shot" "model selection" validation set unreliable cross-validation vision backbone model selection frozen feature evaluation small validation set hyperparameter peer reviewed` | 21 |
| S13 | Web | `"worst-group" model selection small validation sets group accuracy uncertainty model selection Bayesian shrinkage classifier group performance small sample size` | 19 |
| S14 | Web | `"worst-class" "backbone selection" few shot classification labels worst-class accuracy model selection vision transferability metrics 2026` | 12 |
| S15 | Web | `site:openreview.net "Evaluating the Evaluators" "Fit for Purpose" few shot TMLR` | 6 |
| S16 | Web | `site:arxiv.org "worst-class" "selection" worst-class recall small validation set classification "tie" classifier candidates few shot` | 0 |
| S17 | Web | `"Evaluating the Evaluators" few-shot model selection 2025 2026 small validation "few-shot" cross validation ranking classification vision limitations` | 16 |
| S18 | Web | `"ties" "model selection" validation accuracy ties small validation set many classifiers break ties accuracy low data maximin discrete validation image classification` | 13 |
| S19 | Web | `"tie-breaking" model selection validation accuracy discrete ties classifiers competing validation set model selection few shot maximin small group accuracy minimax risk` | 14 |
| S20 | Web | `"worst group accuracy" "model selection" maximin small-group estimation validation tie breaking minority groups` | 16 |

- S1–S5 and S9–S10 led to Renggli, Agostinelli, VIBES, EGiME, and calibration studies. EGiME was read from its arXiv PDF after the direct viewer did not render. No automatically generated abstract was used as numerical evidence.
- S6–S8 and S11–S17 led to Yang and Shimabucoro. When the final version was access-restricted, the version actually read is identified. S16 returned no tool results.
- S18–S20 targeted ties, near-equivalent models, and small groups. Marx et al. were also checked. Forward citation review is incomplete.
- The VIBES repository structure, two split/scoring source files, and all eight result CSVs were inspected. Methods and source revision are documented in [gaps.md](gaps.md).
