# Consolidated Source Search Log

Searches recorded for D1–D4. Counts are discovery-result rows, not a systematic database count. Full-text and access limitations remain attached to each source group.

## Source search · P01 and P02

24 December 2026. The two papers were selected under D1.3, with no year limit. All 9/9 and 8/8 pages were read from rendered PDF pages. Figure 5 of P01 and Figure 1 of P02 were enlarged to check cells. Web search identified sources; result counts were not treated as statistical samples.

| Search | Route | Kept result |
|---|---|---|
| OR1 | Opened the two PDFs and NIST record linked in the plan | Two papers; NIST is metadata cross-check |
| OR2 | `"Experiments" "pictorial information" Kirsch 1957 DOI ACM` | P01, DOI checked against Crossref and printed title |
| OR3 | `"Pattern recognition and reading by machine" Bledsoe Browning DOI 1959 ACM` | P02, DOI checked against Crossref, title, authors, and pages |

Index records are not separate papers. No experiment was rerun. Page numbers refer to printed pagination; PDF links point to those scanned pages.

## Source search · P03, P04b, and P04

On 24 December 2026, opened P03 and P04 PDFs, then traced P04 reference 1 and its bibliography. Web search used default ranking with no date restriction. Result counts below are returned rows from short searches and can overlap. Only checked full texts and bibliographic records are treated as sources.

| ID | Query | Results | Outcome |
|---|---|---:|---|
| SD1 | `site:ijcai.org Fukushima 1979 self organization position invariant 291` | 6 | P04b, official IJCAI PDF |
| SD2 | `"MBE78-109" 福島 位置 1979 神経回路` | 8 | P04a citation only |
| SD3 | `site:direct.mit.edu Backpropagation Applied to Handwritten Zip Code Recognition doi 541` | 5 | P03 DOI checked through MIT Press redirect; read the linked scan |
| SD4 | `site:link.springer.com Fukushima 1980 Neocognitron 193` | 12 | P04 matched by DOI and Crossref |
| SD5 | `福島邦彦 位置ずれに影響されない パターン認識 神経回路 1979 研究会 MBE 109` | 11 | IEICE and NDL records checked separately from P04a |
| SD6 | `福島邦彦 "MBE78-109" 自己組織化 位置ずれ 福島 1979 ネオコグニトロン pdf` | 8 | No new original technical report found |
| SD7 | `"MBE78-109" ネオコグニトロン site:ieice.org OR site:ndlsearch.ndl.go.jp OR site:cir.nii.ac.jp` | 0 | No tool results |

The MIT Press P03 print link returned HTTP 403; Crossref query for P03 returned 429. The 11-page scan opened fully. P04 was read in full from Princeton (10 pages), and P04b from IJCAI (3 pages). No experiment was rerun.

## Source search · P05 to P08

24 December 2026. Full texts were opened through the links above; P05–P08 comprise 7 + 16 + 8 + 47 pages. The table and figure checks use printed pagination. Search-result counts were not preserved for every discovery query, so they remain unknown. Counts of search rows do not establish coverage.

| ID | Search route | Result |
|---|---|---|
| SC1 | Cover–Hart title and journal metadata | P05 full text and theory example checked |
| SC2 | Bag-of-keypoints title / ECCV workshop source | P06 full text, tables, and confusion values checked |
| SC3 | ImageNet database title / CVPR source | P07 full text and separate protocols checked |
| SC4 | LeCun 1998 / MNIST source | P08 full text, split description, and results checked |

The review is selective. It does not claim that every dataset, descriptor, or benchmark from this period has been covered.

## Gap-related search log · S1 to S20

The searches below used default ranking and no year filter. The last column is the number of result-title rows with an identifiable URL in tool output before deduplication; it may include multiple snippets for one work. It is not a database result count or a count of papers read. Academic searches used an index that searches paper text. Original sources for claims used in [the comparison](../topics/03_model_selection_and_research_gaps/gaps.md) were reopened.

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
- The VIBES repository structure, two split/scoring source files, and all eight result CSVs were inspected. Methods and source revision are documented in [the gap review](../topics/03_model_selection_and_research_gaps/gaps.md).
