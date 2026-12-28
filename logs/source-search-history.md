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

## Verification and forward-citation audit · S21 to S24 (25 December 2026)

| ID | Channel | Exact query / target | Outcome |
| --- | --- | --- | --- |
| S21 | OpenAlex + Edinburgh Pure | Reconcile `arXiv:2307.02732` with TMLR 11/2024 Version of Record (`dKKY2mDEnD`, `W7115433132`, Publisher PDF `ShimabucoroEtalTMLR2024EvaluatingtheEvaluators.pdf`) | Confirmed identical CIFAR-FS task-level selection table (shifted from arXiv Table 4 to TMLR Table 5, p. 10: Hold-Out `71.65±0.749`, 5-Fold CV `72.38±0.726`, LOO-CV `73.29±0.738`, Bootstrapping `73.44±0.724`, Oracle `80.11±0.495`); added 4th author R. Chavhan and linear imbalance Table 3; 0 tie mentions across 13 printed pages. |
| S22 | PMLR PDF + GitHub | Audit Yang et al. (2023) `yang23s.pdf` (40 pp., Table 5 p. 7) and `YyzHarry/SubpopBench` `subpopbench/learning/model_selection.py` | Confirmed Table 5 values (`-1.8` Max Worst-Class Accuracy vs `-15.0` Max Overall Accuracy across 6 datasets); 0 tie mentions in PDF; `ValWorstAccAttributeNo` computes `min(per_class recall)` and breaks ties implicitly via `.argmax('val_acc')` and reverse sort order. |
| S23 | GitHub API + raw file | Audit `jorisguerin/vibes-fsl` git tree and `extract_all_backbone_performance.py` at pinned commit `6e350f09ff620b5bf9a1f9363e616b53b21dfe6a` | Confirmed repo contains only 8 aggregate CSVs (`score_val_1`, `score_test_1`, `time_1`; `n_replicates = 1`) and 2 split-index HDF5 files (`eurosat`, `flowers102`). Per-image predictions are not saved. |
| S24 | OpenAlex API (`cites:<wid>`) | Forward-citation pass on Yang 2023 (`W4321855250`, 188 cites), Renggli 2022 (`W3093475474`, 38 cites), Guerin 2024/2025 (`W4403444354`, 1 cite), Shimabucoro TMLR 2024 (`W7115433132`, 4 cites) filtered on title/abstract for `"model selection"`, `"worst-class"`, `"tie-breaking"`, `"backbone selection"` | 0 title/abstract forward cites matched `"worst-class"`, `"tie-breaking"`, or `"backbone selection"` on Yang 2023 and Renggli 2022. Model-selection citing leads logged for R4 screening: `arXiv:2610.34685`, `arXiv:2410.02735`, `arXiv:2509.07955`, `arXiv:2602.06924`, and `doi:10.52202/085713-1233`. Limitation: OpenAlex title/abstract filter can miss body-text discussions and has indexing lag for BMVC 2025 / late-2026 papers. |

## Primary-source screening of S24 leads and 2024–2026 VLM/OOD papers · S25 (25 December 2026)

All 5 `S24` forward-citation leads (Set A: `S25-1`–`S25-5`), 4 core 2024–2026 VLM/OOD/bias papers (Set B: `S25-6`–`S25-9`), and 2 NeurIPS 2026 DINOv2+CLIP follow-ups (`S25-10`–`S25-11`) were verified directly from primary arXiv HTML/PDFs (with page/table verification) plus Crossref, CVF Open Access, and PMLR records. Claims are recorded as `P16-C1`–`P26-C1` in [evidence.csv](../notes/evidence.csv) and synthesized in [gap-synthesis.md](../topics/03_model_selection_and_research_gaps/gap-synthesis.md).

| ID | Channel | Target paper / identifier | Verified venue & status | Outcome & gap-overlap verdict |
| --- | --- | --- | --- | --- |
| S25-1 | arXiv HTML + PDF | Kwon et al. (Oct 2026), *Good Rankings, Poor Choices? Rethinking Language-Only VLM Selection*, `arXiv:2610.34685` | Preprint (arXiv v1, 26 Oct 2026, 25 pp.; no peer-reviewed venue) | Checked Tables 1, 3, 6 (pp. 8–9): 22 tasks, 43 VLMs, TC-ESR mean SR `4.66` / ORNR `17.81%` vs Best fixed `5.52` / `21.55%`. **G1–G5 overlap: None** (language-only zero-shot VLM selection; 0 worst-class recall, 0 ties). Logged as `P16-C1`. |
| S25-2 | PMLR + arXiv PDF | Jiang & Teney (2025), *OOD-Chameleon: Is Algorithm Selection for OOD Generalization Learnable?*, `arXiv:2410.02735` / PMLR v267 `jiang25g` | Peer-reviewed (ICML 2025, 25 pp.) | Checked Tables 1–3 (pp. 6–7): synthetic WG err `19.9±0.1%` vs Oracle `19.0%`; CelebA `47.7/39.1%` vs ERM `57.8/49.1%`; MetaShift `39.0/27.2%` vs ERM `47.1/35.6%`. **G1–G3, G5: None**; **G4: Partial/Adjacent** (training-algorithm meta-selection on fixed backbones). Logged as `P17-C1`. |
| S25-3 | arXiv HTML + PDF | Daniels et al. (Sep 2025), *ACE and Diverse Generalization via Selective Disagreement*, `arXiv:2509.07955` | Preprint (arXiv v1, 9 Sep 2025, 31 pp.; "Under review") | Checked Table 1 (pp. 6–7) & App. G (p. 20): Waterbirds single-label Avg `92.8±0.4%` / WGA `70.9±2.3%` vs DivDis `91.0/67.7%` & ERM `84.7/51.1%`; unsupervised val-loss early stopping on fixed backbones. **G1–G3, G5: None**; **G4: Minimal/Adjacent**. Logged as `P18-C1`. |
| S25-4 | arXiv HTML + PDF | Gourabathina et al. (2026), *Rank-Constrained Adaptation for Reliable Real-World Performance* (MARLA), `arXiv:2602.06924` | Peer-reviewed (Accepted NeurIPS 2026; arXiv v3, 29 Sep 2026, 38 pp.; proceedings PDF pending) | Checked Table 1 (p. 6) & App. G.2: MARLA vs ERM WGA (no group info) Waterbirds `90.1` vs `69.1%`, CelebA `82.8` vs `57.6%`, CheXpert `75.3` vs `41.7%`. Uses val worst-class acc for HPO/early stopping on 1 fixed ERM backbone (full val sets, 0 tie analysis). **G1: Partial/Adjacent (does not solve G1)**; **G4: Partial/Adjacent**; **G2, G3, G5: None**. Logged as `P19-C1`. |
| S25-5 | Crossref API + arXiv PDF | Zheng et al. (2025), *Implicit Modeling for Transferability Estimation of Vision Foundation Models* (ITM), `doi:10.52202/085713-1233` = `arXiv:2510.23145` | Peer-reviewed (NeurIPS 2025, 28 pp.; Curran DOI verified via Crossref) | Checked Table 1 (p. 8) & Tables 7–8 (p. 18): avg weighted Kendall `tau_w = 0.61` vs LogME `0.45`, NLEEP `0.32`. Cites VIBES (ref 13), but evaluates full fine-tuning mean acc/mCA rank correlation (0 worst-class, 0 few-shot `m=1..8`, 0 ties). **G1, G3–G5: None**; **G2: Minimal/Adjacent**. Logged as `P20-C1`. |
| S25-6 | arXiv HTML + PDF | Sarridis, Kompatsiaris & Papadopoulos (2026), *Scaling Vision-Language Models Is Not Enough to Mitigate Bias*, `arXiv:2607.28211` | Peer-reviewed (Accepted ACM MM 2026; arXiv v1, 30 Jul 2026, 10 pp.; proceedings PDF pending) | Checked Tables 1–4 & 8 (pp. 4–8): 194 zero-shot VLMs; params Spearman `rho` IN `+0.68***`, CelebA WGA `+0.48***`, UrbanCars WGA `+0.05 n.s.`; isolated ViT scale UC WGA `-4.22%`; curated `DFNDR-2B 78.7±5.0%` vs `CommonCrawl-2.5B 54.1±18.7%` (`+24.6 pp`). **G4: HIGH OVERLAP** (answers pretraining-scale curation vs scaling; leaves only downstream small-budget scope). **G1–G3, G5: None**. Logged as `P21-C1`. |
| S25-7 | PMLR + arXiv PDF | Li, Klein, Brendel, Geirhos & Zimmermann (2025), *LAION-C: An Out-of-Distribution Benchmark for Web-Scale Vision Models*, `arXiv:2506.16950` / PMLR v267 `li25x` | Peer-reviewed (ICML 2025; arXiv v2 camera-ready, 19 May 2026, 32 pp.) | Checked Table 10 (p. 22) & Table 1 (p. 7): 48,000 samples, 6 distortions; `EVA-G-P14-560 67.5%`, `ViT-L-CLIP 57.8%`, Best human `55.2%`, `GPT-4o 54.1%`, `Gemini 1.5 Pro 50.2%`, `RN50 19.9%`. Full-text scan confirmed **0** DINOv2/fusion mentions and **0** probability calibration/ECE tests (`calibrat` x2 psychophysical only). **G3: Benchmark only**; **G5: Untested in LAION-C**; **G1, G2, G4: None**. Logged as `P22-C1`. |
| S25-8 | arXiv PDF + OpenReview/web | Yang et al. (2025), *Escaping the SpuriVerse: Can Large Vision-Language Models Generalize Beyond Seen Spurious Correlations?*, `arXiv:2506.18322` | Peer-reviewed (NeurIPS 2025 D&B poster; numbers verified on arXiv v1, 23 Jun 2025, 19 pp.) | Checked Tables 1, 2, 4 (pp. 5–8): 124 spurious types (`1,364` MCQs + `1,240` controls); all 15 LVLMs below `40.70%` random guess on anchors (`62.10%–84.68%` fail; best open `37.90%`, `GPT-4o 15.32%`); synthetic finetuning lifts anchors to `78.4–80.0%` with non-spurious drop. **G4: Partial/Adjacent**; **G1–G3, G5: None**. Logged as `P23-C1`. |
| S25-9 | CVF Open Access + arXiv PDF | Tong et al. (2024), *Eyes Wide Shut? Exploring the Visual Shortcomings of Multimodal LLMs* (MMVP), `arXiv:2401.06209` | Peer-reviewed (CVPR 2024; arXiv v2, 25 Apr 2024, 18 pp.) | Checked Tables 1–3, 7 (pp. 6–7, 14–15): 150 CLIP-blind pairs / 300 questions; CLIP MMVP-VLM `19.3%–39.3%`; MoF (`DINOv2+CLIP`) in LLaVA/LLaVA-1.5 lifts MMVP (`5.5->18.7%`, `24.7->28.0/31.3%`) with minor trade-offs; 0 OOD corruption or WGA tests in Tong et al. 2024. Triggered web search for 2025–2026 DINOv2+CLIP follow-ups (`S25-10`, `S25-11`). Logged as `P24-C1`. |
| S25-10 | Web search + arXiv PDF | Kim, Hwang & Cho (2026), *Bridging CLIP with DINO: Cross-Modal Information Maximization for Online TTA* (CDIM), `arXiv:2611.04489` | Peer-reviewed (Accepted NeurIPS 2026; arXiv v1, 3 Nov 2026; proceedings PDF pending) | Checked Tables 1–2 & reliability analysis: frozen `DINOv2+CLIP` cross-covariance logit ensemble for online TTA on ImageNet-C (`34.6%` vs TENT `23.5%` / Mint `25.3%`), CIFAR10-C (`80.4%` vs Mint `67.4%`), CIFAR100-C; reduces ECE (29 ECE mentions); 0 LAION-C tests. **G5: Direct overlap on OOD corruptions**; **G3: Adjacent overlap on corruption ECE**. Logged as `P25-C1`. |
| S25-11 | Web search + arXiv PDF | Rammohan, Ha & Vondrick (2026), *$A^2$: Smaller Self-Supervised ViTs Localize Better than Larger Ones*, `arXiv:2606.03148` | Peer-reviewed (NeurIPS 2026; arXiv v2, 10 Nov 2026; proceedings PDF pending) | Checked Tables 1–3: small SSL ViT (`DINOv2/DINOv3`) crop localization + large ViT/OpenCLIP embedding improves WGA across 5 benchmarks without group labels (Waterbirds `94.4%` vs `92.8%`; Spawrious O2O `79.9%` vs `77.7%`); 0 LAION-C tests. **G5 & G4: Direct overlap on DINO+CLIP / SSL+VLM combination for WGA**. Logged as `P26-C1`. |

**S25 access and search limits:**
- OpenAlex API returned HTTP 429 during automated citation-graph traversal for LAION-C (`2506.16950`) and MMVP (`2401.06209`); 2025–2026 DINOv2+CLIP follow-ups (`S25-10`, `S25-11`) were found via web search and verified directly from arXiv HTML/PDFs rather than an exhaustive citation-graph sweep.
- Final published proceedings PDFs are not yet available for NeurIPS 2026 (`2602.06924`, `2611.04489`, `2606.03148`) and ACM MM 2026 (`2607.28211`); page/table citations reference the inspected arXiv PDFs (`v3`/`v1`/`v2`).
- For `2506.18322` (SpuriVerse), numbers were verified on arXiv v1 (19 pp.) while NeurIPS 2025 D&B acceptance was confirmed via OpenReview/NeurIPS web records rather than a separate OpenReview camera-ready download.
- For `2510.23145` (`doi:10.52202/085713-1233`), Curran/NeurIPS DOI metadata was verified via Crossref API and full text/tables were verified from the matching NeurIPS 2025 camera-ready arXiv PDF (28 pp.).

## Expanded-scope 2025–2026 image-classification frontier screening · S26 (25 December 2026)

Following a user request to explore beyond the current repository paper set while staying strictly within **image processing and image classification** (no detection, segmentation, video, or non-vision tasks), 13 core and counterevidence papers (`P27-C1`–`P39-C1`) plus 2 dropped counterevidence papers (`VEST` `arXiv:2506.04713v5`, `2SFS` `arXiv:2503.11609v1` CVPR 2025) were verified via arXiv API and direct PDF/abstract inspection to evaluate expanded-scope candidates `G6`–`G8` in [gap-synthesis.md](../topics/03_model_selection_and_research_gaps/gap-synthesis.md).

| ID | Channel | Target paper / identifier | Verified venue & status | Role & verified outcome |
| --- | --- | --- | --- | --- |
| S26-1 | arXiv API + PDF | Sharma & Dutta (Aug 2026), `arXiv:2608.19376v1` | Peer-reviewed (ECCV 2026 UNCV Workshop, 34 pp.) | Core support **G6** (`P27-C1`): ImageNet-Sketch CLIP APS worst-class cov = `0.00` across split-CP, source-Mondrian, clustered CP, and Conf-OT; selective (`k<=5`, 47% retained) leaves worst-class cov `N/A`; SigLIP-so400m leaves `11%` of classes below `0.70`; 0 mentions of linear probe/LoRA/adapter/disparity/worst-group. |
| S26-2 | arXiv API + PDF | Sahoo et al. (Oct 2026), `arXiv:2611.00026v1` | Preprint (arXiv v1, 20 pp.) | Core support **G6** (`P28-C1`): Waterbirds 80% cov softmax margin has `2.5–5.5x` larger group coverage gap than max logit; background-swap ratio `1.67`/`1.56`/`1.39` over `23,176` composites; NICO++ max logit worsens worst-context err `+5.4` to `+6.6 pp`; 0 worst-class/few-shot/adapter mentions. |
| S26-3 | arXiv API + PDF | Silva-Rodríguez et al. (May 2025), `arXiv:2505.24693v1` (`Conf-OT`) | Peer-reviewed (CVPR 2025) | Counterevidence **G6** (`P29-C1`): ~20% set-efficiency gain under exchangeability (Sec 5 p. 8), but re-audit (`2608.19376` Table 3) shows `0.00` worst-class cov under Sketch shift. |
| S26-4 | arXiv API + PDF | Akhtar & Tanveer (Jul 2026), `arXiv:2607.28696v1` (`CALCoDe`) | Preprint (arXiv v1, 26 pp.) | Counterevidence **G6** (`P30-C1`): ISIC 2019 avg worst-class accepted cov `0.970` vs `0.926`/`0.864`, but Sec 6.4 p. 12 requires 4 disjoint labeled partitions on small-K frozen medical VLMs only (0 ImageNet/few-shot). |
| S26-5 | arXiv API + PDF | Octadion et al. (Oct 2026), `arXiv:2610.25349v1` (`PCC`) | Preprint (arXiv v1, 23 pp.) | Counterevidence **G6** (`P31-C1`): ID supervised ImageNet `+0.058 [0.006, 0.110]` worst-class cov on 300 zero-cal classes; Fig 2 p. 8 establishes `~35` test imgs/class measurability floor; 0 VLM/shift/abstention mentions. Rules out naive ID supervised zero-cal CP. |
| S26-6 | arXiv API + PDF | Sheng et al. (Oct 2025), `arXiv:2506.24000v2` (`TTA-VLM`) | Peer-reviewed (NeurIPS 2025 D&B Track, 22 pp.) | Core support **G7** (`P32-C1`): 7/8 episodic TTA methods hurt SigLIP fine-grained acc; 12/12 TTA methods worsen CLIP-RN50 ECE (`+5.46` to `+46.88 pp` on IN-X); 7/7 episodic degrade OOD AUROC; 0 mentions of worst-class, ImageNet-C, corruption, or stopping. |
| S26-7 | arXiv API + PDF | Adachi et al. (Sep 2026), `arXiv:2505.12912v2` (`UnInfo`) | Peer-reviewed (Accepted TMLR) | Core support **G7** (`P33-C1`): ImageNet-C sev-5 LAION-2B CLIP ViT-B/16 (`UnInfo 27.10%` vs `No-adapt 23.09%`, `Mint 29.14%`); Mint/BATCLIP underperform No-adapt on specific corruptions; 0 worst-class/calibration/model-selection mentions. |
| S26-8 | arXiv API + PDF | Huang et al. (Aug 2026), `arXiv:2608.02216v1` (`LMR`) | Peer-reviewed (ACM MM 2026, 13 pp.) | Counterevidence **G7** (`P34-C1`): strong CLIP corruption mean acc (`C10-C 77.91%`, `C100-C 53.29%`, `IN-C 36.08%`), while BATCLIP/BITTA drop below CLIPZS on IN-A/R/S/V2; 0 worst-class/calibration/SigLIP/gating mentions. |
| S26-9 | arXiv API + PDF | Jhawar & Wang (Sep 2026), `arXiv:2609.11235v1` | Preprint (under review ICLR 2027, 18 pp.) | Counterevidence + bridge **G7** (`P35-C1`): proves matched IID vs correlated streams flip oracle TTA action in `33/36` DomainNet-126 pairs; `ORDER11 RF` achieves `0.034 pp` regret vs `1.933 pp` `SOURCE/KEEP`; CNN accuracy only (0 VLMs/ECE/worst-class). |
| S26-10 | arXiv API + PDF | Anzaku et al. (May 2025), `arXiv:2412.18409v2` | Preprint (arXiv v2, 34 pp.) | Support + counterevidence **G8** (`P36-C1`): 315 supervised DNNs on ImageNetV1-ReaL (`15.89%` ML) & ImageNetV2-ML (`48.51%` ML), rank shifts up to `+71`; rules out naive supervised CNN/ViT ranking shift; 0 SigLIP/DINOv2/VLM/worst-class/ECE. |
| S26-11 | arXiv API + PDF | Kisel et al. (Oct 2026), `arXiv:2603.06578v3` (`ReGT`) | Preprint (arXiv v3, 23 pp.) | Core support **G8** (`P37-C1`): `31,250` reannotated ImageNet-1k images (`57.8%` single, `37.9%` multi, `4.3%` none); ReGT-ImGT acc gains differ sharply by family (MLLMs `+6.0..+10.8`, VLMs `+3.0..+4.1`, DINOv3 k-NN `+1.4`, supervised `+1.3..-0.1`); ReGT not yet public; 0 DINOv2/worst-class/ECE. |
| S26-12 | arXiv API + PDF | Pang et al. (May 2025), `arXiv:2505.16149v1` (`REVEAL`) | Preprint (arXiv v1, 19 pp.) | Core support **G8** (`P38-C1`): audits co-existing/noisy labels across 6 benchmarks and VLM class-prior bias (Qwen, Janus). |
| S26-13 | arXiv API + PDF | Herzog & Müller (May 2026), `arXiv:2603.16100v2` | Peer-reviewed (Accepted CVPR 2026, 13 pp.) | Supporting mechanism **G8** (`P39-C1`): p. 7 Table 2 (11 datasets, image-only few-shot ViT-B, no text prompts), 16-shot Prototype/LDA `SigLIP 82.5/85.3%` and `SigLIP2 83.0/86.5%` beat `DINOv2 78.2/83.3%` (`CLIP 73.5/79.5%`); refutes CLIP intra-modal misalignment, attributing failures to task ambiguity. |
| S26-Drop | arXiv API + PDF | `VEST` (`arXiv:2506.04713v5`, Nov 2026 preprint) & `2SFS` (`arXiv:2503.11609v1`, CVPR 2025) | Preprint / CVPR 2025 | Screened & dropped candidate: *ID-vs-OOD validation paradox in few-shot VLM fine-tuning* already directly addressed by retrieved-OOD Pareto validation (`gF1`) and two-stage frozen-PEFT linear probing. |

**S26 access and search limits:**
- Screening used web search + arXiv API + direct arXiv PDF inspection (`pymupdf`); no exhaustive OpenAlex citation-graph pass was run for `G6`–`G8`.
- Late-2026 peer-reviewed acceptances (`2608.19376` ECCV 2026 UNCV W, `2608.02216` ACM MM 2026, `2505.12912` TMLR) were verified from their latest arXiv PDFs (`v1`/`v2`), not separate publisher Version of Record PDFs.
- Four adjacent counterevidence leads were not downloaded in full PDF and remain explicitly tracked as open blockers before D5: `SCRC` (`arXiv:2512.12844v2`, abstract audited only) and `Kandinsky CP` (`arXiv:2502.17264`) for **G6**; ICLR 2026 Long-Tailed VLM-TTA (Wang et al.) and NeurIPS 2025 `ClipTTA` for **G7**.
- Single-scout screening; independent second-reader verification is required per [PLAN.md](../.tmb/PLAN.md) §2 and [DELEGATES.md](../.tmb/DELEGATES.md).


## D3 Primary-Table Verification & S26 Counterevidence Resolution · S27 (27 December 2026)

To complete the four planned D3 source-table verifications (`PLAN.md` §4 `D3.1`–`D3.4`) and resolve the open `S26`/`S25` counterevidence PDFs for `G6`, `G7`, `G4`, and `G3`, 13 full arXiv PDFs were downloaded and audited programmatically (`pymupdf` exact table extraction + whole-word keyword counts) alongside targeted arXiv API queries for `G1`, `G4`, `G7`, and `XG01`. All 14 newly verified claims are logged as `P40-C1`–`P52-C1` in [evidence.csv](../notes/evidence.csv) (raising the ledger to **63 verified rows**).

| ID | Channel | Target paper / identifier | Verified venue & status | Role & verified outcome |
| --- | --- | --- | --- | --- |
| S27-1 | arXiv PDF | Bruna & Mallat (2012/2013), `arXiv:1203.1513v2` (15 pp.) | Peer-reviewed (IEEE TPAMI 2013; verified on arXiv v2) | **D3.1 & D3.2 verified (`P40-C1`, `P40-C2`):** Table 4 (p. 13) exact MNIST cells verified (`60k` SVM: pixels `1.4%` vs order-2 scattering `0.43%`, `-0.97 pp`; `300`-sample exception: order-1 scattering SVM `8.0%` worse than Windowed Fourier `7.4%`; order-2 PCA vs SVM flips between `10k` `-0.12 pp` and `20k` `+0.21 pp`, confounded by Eq. 19 supremum re-normalization). |
| S27-2 | arXiv PDF | He et al. (2015/2016), `arXiv:1512.03385` (12 pp.) | Peer-reviewed (CVPR 2016; verified on arXiv PDF) | **D3.3 verified (`P41-C1`):** Table 2 & Fig. 4 (p. 5) exact ImageNet 10-crop val top-1 errors verified (18-layer plain `27.94%` vs ResNet `27.88%`, `0.06 pp`; 34-layer plain `28.54%` vs ResNet `25.03%`, `3.51 pp`, Option A zero extra params, single run). |
| S27-3 | arXiv PDF | Liu et al. (2022), `arXiv:2201.03545` (15 pp., ConvNeXt) | Peer-reviewed (CVPR 2022; verified on arXiv PDF) | **D3.4a verified (`P42-C1`):** §2.1 (p. 3) verified: modernized 300-epoch ViT-style training recipe lifts standard ResNet-50 ImageNet-1k top-1 accuracy `76.1% -> 78.8%` (`+2.7 pp`) with architecture unchanged. |
| S27-4 | arXiv PDF | Oquab et al. (2023/2024), `arXiv:2304.07193` (TMLR 01/2024) | Peer-reviewed (TMLR 01/2024; verified on arXiv PDF) | **D3.4b verified (`P43-C1`):** Table 1 (p. 8) verified: `+LayerScale, Stochastic Depth (0.4)` moves k-NN `74.5% -> 75.4%` (`+0.9 pp`) vs linear `83.2% -> 82.0%` (`-1.2 pp`); 3 additional rows in Table 1 also reverse direction (`+128k prototypes`, `+SwiGLU`, `+Untying heads`). |
| S27-5 | arXiv PDF | Xu, Guo & Wei (Apr 2026), `arXiv:2512.12844v2` (`SCRC`, 25 pp.) | Preprint (arXiv v2, 27 Apr 2026) | **G6 counterevidence CLEARED (`P44-C1`):** IID CIFAR-10 & DRD (ResNet-34) marginal selective coverage/risk only; `0` whole-word mentions of `CLIP`, `SigLIP`, `VLM`, `worst-class`, `disparity`, `Mondrian`, or `class-conditional`. |
| S27-6 | arXiv PDF | Bairaktari, Wu & Wu (2025), `arXiv:2502.17264` (`Kandinsky CP`, 28 pp.) | Preprint / theory (arXiv PDF) | **G6 counterevidence CLEARED (`P45-C1`):** Overlapping fractional `(X,Y)` group-conditional CP requiring i.i.d. data or known density ratio and `O(|Y|*T_qr)` test-time quantile regression; `0` mentions of `CLIP`, `SigLIP`, `VLM`, `worst-class`, `abstention`, `disparity`, `selective`, or `ImageNet`. |
| S27-7 | arXiv PDF | Lafon et al. (2025), `arXiv:2507.14312` (`CLIPTTA`, 25 pp.) | Peer-reviewed (NeurIPS 2025; verified on arXiv PDF) | **G7 counterevidence CLEARED & strong baseline added (`P46-C1`):** Soft contrastive TTA + OCE across 75 datasets (`IN-C 41.1%` vs CLIP `25.5%`, TENT `17.6%`, TDA `26.8%`); `0` whole-word mentions of `ECE`, `calibration`, `worst-class`, `SigLIP`, `gating`, or `stopping`. |
| S27-8 | arXiv PDF | Huang et al. (2026), `arXiv:2606.14299` (`TTABC`, 25 pp.) | Peer-reviewed (NeurIPS 2026; verified on arXiv PDF) | **G7 corroborated & CLEARED (`P47-C1`):** Benchmarks >20 TTA4CLIP methods on CLIP ViT-B/16; proves "no silver bullet across shifts" (norm-layer `DeYO 34.98%` leads corruptions while `R-TPT 4.54%`/`BCA 3.93%` collapse; state-based `OnZeta 69.39%` leads fine-grained; unreset online TPT collapses `<10%->3%`); `0` whole-word mentions of `ECE`, `worst-class`, `SigLIP`, `gating`, or `stopping`. |
| S27-9 | arXiv PDF | Mulchandani & Kim (2025), `arXiv:2503.18258` (16 pp.) | Peer-reviewed (ICLR 2025; verified on arXiv PDF) | **G4 pruning audit (`P48-C1`):** Hardest-sample per-class pruning severs spurious correlations without group labels or HPO; `0` backbone-selection mentions. |
| S27-10 | arXiv PDF | Hassan, Khare & Paik (2026), `arXiv:2606.11761` (`RCAP`, 14 pp.) | Preprint / UAI 2025 lineage (arXiv PDF) | **G4 pruning audit (`P49-C1`):** Dynamic class-aware probabilistic pruning beats full data on Waterbirds (`92.09%` at 70% prune vs `90.27%`) and CelebA (`92.30%` at 50% prune vs `90.14%`) with `8.69x` speedup; `0` backbone-selection mentions. |
| S27-11 | arXiv PDF | Deng, Lin & Yang (Oct 2026), `arXiv:2610.06846` (27 pp.) | Preprint (arXiv v1) | **G4/G1 frozen-backbone audit (`P50-C1`):** GroupDRO collapses `85.7% -> 45.5%` WGA under raw retrained linear head on CelebA-Std (`BFR+GroupDRO 61.2%`; `LEACE-cond 65.6%`); explicitly reports worst-class L2 selection noise on skewed validation splits (94% blond female). |
| S27-12 | arXiv PDF | Naganuma et al. (2025), `arXiv:2307.08187` (43 pp.) | Peer-reviewed (TMLR 04/2025; verified on arXiv PDF) | **G3/G4 calibration & OOD selection audit (`P51-C1`):** 100 models, >120k GPU hrs, 5 OOD datasets: pretrained backbone selection adds `+4.7` to `+22.7 pp` OOD acc over best DG algorithm and larger models/datasets jointly improve ECE; `0` LAION-C or worst-class mentions. |
| S27-13 | arXiv PDF | Roschewitz et al. (2025), `arXiv:2507.07780` (39 pp.) | Peer-reviewed (TMLR 10/2025; verified on arXiv PDF) | **G3 shift-calibration audit (`P52-C1`):** 8 real-world shift datasets across 6 scratch + 5 foundation encoders (incl. DINOv2, CLIP, SigLIP): LS+ER + OOD-exposed post-hoc calibration are most robust; specialized shift calibrators do not consistently beat simpler baselines; `0` LAION-C or worst-class mentions. |
| S27-14 | arXiv API | `all:"worst-class" AND all:"model selection" AND all:"tie"` and `all:"worst-class" AND all:"backbone selection"` | arXiv API query (27 Dec 2026) | **0 hits** on both queries (`G1` arXiv guard). Also queried `ti:"Long-tailed Test-Time Adaptation"` (0 arXiv hits) and `ti:"Certified Stopping"` (0 arXiv hits). |

**S27 auxiliary resource & benchmark verification:**
- Verified project/code links stated in primary PDFs: `TTABC` (`https://walawalagoose.github.io/TTABC/`, `arXiv:2606.14299` p. 1) and `CLIPTTA` (`arXiv:2507.14312` p. 1, official repository noted in abstract).
- Verified public dataset group/class sizes via web documentation: `Waterbirds` test split has `5,794` images across 4 groups (`2,255`, `2,255`, `642`, `642` — all `>=35`); `ImageNet-Sketch` has `50,000` nominal (`~50`/class across 1,000 classes; exact per-class min must be verified when loading local files).

**S27 remaining access limits (`[Open/Unverified]` — Inaccessible Prior-Art Registry):**
- **`O1`:** Wang et al., *Long-tailed Test-Time Adaptation for Vision-Language Models* (`L-TTA`, ICLR 2026, OpenReview) — behind browser/anti-bot verification (not bypassed); verified only from public OpenReview/ICLR summary (Synergistic Prototypes, Rebalancing Shortcuts, Balanced Entropy Minimization). Must be manually downloaded before advancing **G7** past D4.5.
- **`O2`:** *Certified Stopping for Active Model Selection* (`openreview.net/forum?id=n7HVyAoPNh`, ICLR 2027 submission) — behind browser/anti-bot verification (not bypassed); verified only from public summary (completion certificates, `FrontierCut`, `CertSELECT`). Must be manually downloaded before advancing **XG01** past D4.5.
- Independent human second-reader sign-off (`tducn`, `Tony`, or `Ân` in [DELEGATES.md](../.tmb/DELEGATES.md)) remains open; the completed automated EGM Goldfish adversarial review (3 fresh-context reviewers) is recorded in [research-pathways.md](../topics/03_model_selection_and_research_gaps/research-pathways.md) §6.


## Scientific Literature Plugin Verification Sweep (OpenAlex + arXiv) · S28 (27 December 2026)

Using the newly installed `scientific-literature` plugin (`literature-search-openalex` CLI `openalex_cli.py` and `literature-search-arxiv` CLI `search_arxiv.py`/`download_paper.py`), resolved the former `O1` blocker (`L-TTA`, ICLR 2026) via OpenAlex open-access conference PDF fallback and audited a newly surfaced Dec 2026 non-IID VLM-TTA paper (`arXiv:2612.32927`), raising `notes/evidence.csv` to **65 verified rows** (`P01-C1`–`P54-C1`).

| ID | Channel | Query / Identifier | Outcome |
| --- | --- | --- | --- |
| S28-1 | OpenAlex CLI + PDF | `W7236515345` (*Long-tailed Test-Time Adaptation for Vision-Language Models*, Wang et al., ICLR 2026, 39 pp.) | **Former `O1` RESOLVED (`P53-C1`):** Downloaded official ICLR 2026 conference PDF (`proceedings.iclr.cc`). Whole-word audit confirms **0** mentions of `ECE`, `calibration`, `worst-class`, `gating`, or `stopping` (tests `SigLIP` and long-tailed accuracy/Macro-F1 only: `HM` LT-CDB `67.20`, LT-CB `46.08`). Unblocks `G7`! |
| S28-2 | OpenAlex + arXiv CLI + PDF | `W7252861152` / `arXiv:2612.32927` (Quanrui Feng, Dec 2026, 8 pp., *Exposure-Gated Logit Standardization for Non-IID TTA of VLMs*) | **New `G7` counterevidence audited (`P54-C1`):** Gates per-class EMA logit standardization (`RA-LAST`/`PI-LAST`) under bursts (`+7.79 pp` vs LAST) and long-tail (`+16.14 pp`). Whole-word audit confirms **0** mentions of `ECE`, `worst-class`, `SigLIP`, `stopping`, or `CIFAR-100-C`, and no `Adapt-vs-Keep-vs-Reset` gate. |
| S28-3 | arXiv Plugin CLI | `all:"worst-class" AND all:"conformal" AND all:"CLIP"` | **2 total hits on arXiv** — both already audited (`2607.28696v1` `CALCoDe` `P30-C1` and `2608.19376v1` `Sharma & Dutta` `P27-C1`), confirming high coverage on `G6`. |
| S28-4 | arXiv Plugin CLI | `all:"test-time adaptation" AND all:"SigLIP" AND all:"calibration"` | **1 total hit on arXiv** — already audited (`2506.24000v2` `TTA-VLM` `P32-C1`), confirming zero direct `SigLIP` TTA calibration-gating overlap on `G7`. |
| S28-5 | OpenAlex CLI | `--search "Certified Stopping for Active Model Selection"` | `O2` (ICLR 2027 submission) not yet indexed in OpenAlex; remains `[Open/Unverified]` for Tier 3 `XG01`. |
