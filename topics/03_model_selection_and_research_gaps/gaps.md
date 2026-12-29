# Preliminary research-gap review: validation ties and worst-class recall

**Status:** exploratory review, not a confirmed novelty claim. Updated 25 December 2026 with primary-source audits (`S21–S26`): Shimabucoro et al. reconciled against TMLR 11/2024, Yang et al. (2023) and `SubpopBench` tie handling checked, pinned VIBES repo tree verified to contain aggregate CSVs only, all five `S24` OpenAlex forward-citation leads plus 2024–2026 VLM/OOD/fusion papers screened in `S25` (`P16-C1`–`P26-C1`), and expanded-scope 2025–2026 image-classification candidates (`G6`–`G8`) screened in `S26` (`P27-C1`–`P39-C1`). For the full multi-candidate comparison (`G1`–`G5`, historical seeds `H1`–`H2`, and transparently separated expanded-scope candidates `G6`–`G8`), `PLAN.md` §5 Decision Tables, and completed `DELEGATES.md` Decision Cards, see [gap-synthesis.md](gap-synthesis.md). D4 remains open (D4.5 NOT passed) pending per-image prediction data, an application-justified practical threshold `delta`, second-reader review, and scope approval. No new model experiment was run.

## Candidate G1

When per-class validation data are scarce and the weakest class matters, under what conditions does choosing a pretrained feature extractor by worst-class recall improve worst-class recall on independent images, and when is the choice determined by tie-breaking?

This is a model-selection question. A useful answer needs to show a decision change and an independent outcome benefit, not merely different rankings.

### Mathematical boundary at one validation example per class

With exactly one validation image per class, each class recall is either zero or one. If any class is wrong, minimum recall is zero; if all are correct, it is one. Therefore, maximizing minimum recall and then breaking ties by mean accuracy selects from the same winning set as maximizing mean accuracy directly. This identity is analytic and requires no GPU experiment. The question is nontrivial only above one validation image per class, where minimum recall can take more values and still be noisy.

### VIBES aggregate CSV reanalysis

The public CSV revision is [`6e350f09ff620b5bf9a1f9363e616b53b21dfe6a`](https://github.com/jorisguerin/vibes-fsl/tree/6e350f09ff620b5bf9a1f9363e616b53b21dfe6a/results). Eight CSV files were recomputed independently, grouping by dataset/shots and classifier. Each group has 1,322 model rows. Top ties were defined by exact equality to the maximum unrounded `score_val_1`. The table in [vibes-ties.csv](vibes-ties.csv) reports the corresponding test-score range.

Twelve of 24 groups have multiple validation-accuracy leaders. The largest test-accuracy range among tied leaders occurs on CIFAR-10, 10 shots, nearest centroid, where 26 models tie at 100% validation accuracy and test accuracy spans 93.38% to 98.60% (5.22 percentage points). For CIFAR-10, 10 shots, logistic regression, 39 models tie at 100% validation accuracy; their test accuracy ranges from 94.18% to 98.80% (4.62 percentage points). For Flowers102, 10 shots, logistic regression, 80 leaders tie; the range is 0.5264 points. The mean test score among the 39 CIFAR-10 logistic leaders is 97.2418%; this is descriptive of this table, not an allowed selection rule because test labels must remain unseen.

**Recomputation:** for each CSV and classifier, take every row whose `score_val_1` equals the group maximum; count rows and compute min, mean, and max of `score_test_1` on those rows, multiplied by 100. The range is max minus min in percentage points. Example SQL:

```sql
WITH ranked AS (
  SELECT *, MAX(score_val_1) OVER (PARTITION BY dataset_shots, classifier) AS best
  FROM scores
)
SELECT dataset_shots, classifier, COUNT(*) AS n_top_tied,
       100 * MIN(score_test_1) AS test_min_pct,
       100 * AVG(score_test_1) AS test_mean_pct,
       100 * MAX(score_test_1) AS test_max_pct,
       100 * (MAX(score_test_1) - MIN(score_test_1)) AS test_range_pp
FROM ranked WHERE score_val_1 = best
GROUP BY dataset_shots, classifier;
```

These ranges are not expected regret, confidence intervals, or estimates for a deployable tie rule. A direct audit of the pinned VIBES repository tree and `extract_all_backbone_performance.py` (`P15-C2`, `S23`) confirms that only 8 aggregate CSVs (`score_val_1`, `score_test_1`, `time_1`; `n_replicates = 1`) and 2 split-index HDF5 files (`eurosat`, `flowers102`) are stored; `evaluate_fsl_classifier` returns scalar accuracies and discards per-image predictions, and regenerating features for the full pool requires >1 TB of storage. Worst-class recall therefore cannot be computed from the public VIBES artifacts. Files share many models and are not independent studies. The VIBES split/scoring code uses stratification and `random_state=42`; Flowers102 uses a separate index file. A `shots` filename does not guarantee a balanced per-class count. At the pinned revision, some CSVs contain four classifiers although the run configuration enables two. This analysis uses the rows actually present. The VIBES curve helper uses logistic scores as its target even for other classifier comparisons; this table instead uses the same classifier for validation and test columns and does not reproduce that paper curve. See the pinned [helper code](https://github.com/jorisguerin/vibes-fsl/blob/6e350f09ff620b5bf9a1f9363e616b53b21dfe6a/helpers.py#L68) and [export script](https://github.com/jorisguerin/vibes-fsl/blob/6e350f09ff620b5bf9a1f9363e616b53b21dfe6a/extract_all_backbone_performance.py#L31).

## Closest prior work checked

| Work | What it covers | Remaining distinction / caution |
|---|---|---|
| Renggli et al. (2022), [arXiv:2010.06402](https://arxiv.org/abs/2010.06402) | Transfer-model selection and regret, including k-NN and linear evaluation | Broad claims that these selection mechanisms are unstudied are unsupported. Check exact target, candidate set, and budget before claiming distinction. |
| Agostinelli et al. (2022), [arXiv:2204.01403](https://arxiv.org/abs/2204.01403) | Transferability estimators compared across ranking criteria | Ranking conclusions change with the metric; do not treat one correlation measure as universal. |
| Guerin et al. (2025), [BMVC paper](https://bmva-archive.org.uk/bmvc/2025/assets/papers/Paper_788/paper.pdf) and [VIBES data](https://github.com/jorisguerin/vibes-fsl) | Efficient backbone search under limited data and time | Does not report minimum-class recall in the checked comparison. CSVs lack per-image outputs. |
| Jin et al. (2026 v1), [arXiv:2610.27029](https://arxiv.org/abs/2610.27029) | EGiME uses unlabelled pools to reduce model-ranking mistakes | Uses unlabelled images and a different protocol; comparison is not direct. |
| Yang et al. (2023), [PMLR paper](https://proceedings.mlr.press/v202/yang23s.html) & [SubpopBench](https://github.com/YyzHarry/SubpopBench/blob/main/subpopbench/learning/model_selection.py) | Directly evaluates model selection by worst-class accuracy when validation attributes are unavailable. Table 5 (p. 7) reports an average test worst-group accuracy difference of −1.8 for max worst-class accuracy versus −15.0 for max overall accuracy across 6 datasets, relative to the oracle. | Directly rules out a broad claim that worst-class validation selection is unexplored. Audit (`P13-C2`, `S22`) confirms 0 mentions of ties/tie-breaking in the 40-page PDF; `ValWorstAccAttributeNo` computes `min(per_class recall)` and breaks ties implicitly by `.argmax('val_acc')` and reverse sort order. Protocol also differs: selects checkpoints/hyperparameters on large validation sets rather than few-shot (`m=1..8`/class) pools of pretrained vision backbones. |
| Shimabucoro et al. (TMLR 11/2024; arXiv 2023), [OpenReview dKKY2mDEnD](https://openreview.net/forum?id=dKKY2mDEnD) & [arXiv:2307.02732](https://arxiv.org/abs/2307.02732) | Task-level few-shot validation procedures (Hold-Out, 5-fold CV, LOO-CV, Bootstrapping) and linear imbalance analysis (TMLR Table 3). | Reconciled (`P14-C1`, `S21`) against the published TMLR 11/2024 Version of Record (4 authors including R. Chavhan): CIFAR-FS task-level selection table shifted from arXiv Table 4 to TMLR Table 5 (p. 10) with identical numbers — Hold-Out `71.65±0.749%`, 5-Fold CV `72.38±0.726%`, LOO-CV `73.29±0.738%`, Bootstrapping `73.44±0.724%`, Oracle `80.11±0.495%`. Zero mentions of ties/tie-breaking across all 13 printed pages. |
| Marx et al. (2020), [ICML paper](https://proceedings.mlr.press/v119/marx20a.html) | Different models can make different predictions on the same examples despite similar aggregate quality | Prevents presenting disagreement among near-equal models as novel by itself. |
| VIBES | Backbone selection over low-data settings | Current aggregate files do not permit per-class recall or image-level paired analysis. |

## Falsifiable study proposal (requires approval before D5)

**Question:** As the number `m` of labelled validation examples per class increases, does worst-class selection increasingly differ from mean-based selection and improve out-of-sample minimum recall, or does it only change the identity of the winner?

- **Candidate task:** begin with CIFAR-10; add CIFAR-100 only if resources permit. Treat the datasets as separate tasks. Test `m = 1, 2, 4, 8` with nested validation samples. The `m=1` condition checks the analytic equivalence above. Prespecify one primary condition before test access. Different datasets also differ in content and difficulty; use subsets from a common source to isolate class count.
- **Freeze learning:** select three public pretrained feature extractors and one linear classifier in advance. Freeze model version, feature layer, preprocessing, training split, and trained candidate predictions as `m` varies. Check image duplicates and source-based splits. Every rule sees exactly the same `m` validation images per class in a given replicate. Increasing `m` increases selection budget; do not describe it as a fixed-total-budget comparison.
- **Selection rules:** A, maximize mean recall; B, maximize minimum recall and break ties with mean recall; C, maximize minimum recall then sample uniformly among ties; D, maximize average recall over the lowest 20% of classes as a less single-class-sensitive control. A, B, and D share a prespecified final tie rule. Record a seed or compute the uniform expectation over tied candidates. Never use test scores to break ties.
- **Separate effects:** B−A estimates the incremental effect of prioritizing the weakest class. B−C isolates the tie-breaking contribution. For a fixed tied set, the expectation for C can be computed as the mean test score across its candidates after choices are locked. Do not ensemble candidate predictions. If the chosen model changes but quality does not, there is no demonstrated application value.
- **Metrics:** primary outcome is paired difference in test minimum recall, in percentage points. Also report mean recall, weakest-class identity, number of tied leaders, tie rate, selection-change rate, and frequency with which a tie changes the decision. Include all replicates, not only cases where B wins. Estimate uncertainty across label resamples conditional on a fixed test set; separately estimate image/source sampling uncertainty before generalizing to new images.
- **Falsification:** drop novelty if prior work measures the same rule and endpoint. Do not recommend B for a condition if the upper bound on benefit is below a prespecified useful threshold. If B beats C but not A, attribute any benefit to tie-breaking. Wide uncertainty means inconclusive. Never set the useful threshold after viewing test results.

## Other candidate directions

**G2 · k-NN versus linear probe for feature selection.** Lower priority because Renggli et al. already compare these evaluators and regret. [DINOv2 Table 1](https://arxiv.org/pdf/2304.07193#page=8) shows a reversal for one training change, but a viable contribution must show that choosing differently changes the deployed result at the same label budget and with the same final classifier.

**G3 · Calibration on LAION-C.** Deferred. [Model selection and calibration](https://arxiv.org/pdf/2307.08187), [LAION-C benchmark](https://proceedings.mlr.press/v267/li25aw.html) (`P22-C1`, Fanfei Li et al., which contains 0 probability calibration/ECE tests), [calibration under shift](https://arxiv.org/pdf/2507.07780), and NeurIPS 2026 [CDIM](https://arxiv.org/pdf/2611.04489) (`P25-C1`, corruption ECE on ImageNet-C/CIFAR-C) cover substantial adjacent ground. Changing the image set alone is not a clear contribution. Check duplicates across corruption levels and how class probabilities are aggregated.

**G4 (data curation vs backbone selection for worst-group accuracy), G5 (DINOv2+CLIP fusion under OOD/corruptions), historical seeds H1–H2, and expanded-scope 2025–2026 image-classification candidates G6–G8.** Evaluated alongside G1–G3 with full `PLAN.md` §5 scoring and `DELEGATES.md` Decision Cards (keeping current-scope vs expanded-scope candidates transparently separated) in [gap-synthesis.md](gap-synthesis.md).

## Forward citation pass and S25 primary-source screening (25 December 2026)

Logged in [source-search-history.md](../../logs/source-search-history.md) (`S24` and `S25`):

- **Yang et al. (2023)** (`W4321855250`, 188 OpenAlex citations): 9 title/abstract matches for `"model selection"`; **0** matches for `"worst-class"`, `"tie-breaking"`, or `"backbone selection"`. All three 2025–2026 leads were verified in full in `S25`: *OOD-Chameleon* (`P17-C1`, ICML 2025, `arXiv:2410.02735`), *ACE* (`P18-C1`, preprint `arXiv:2509.07955`), and *MARLA* (`P19-C1`, NeurIPS 2026 accepted, `arXiv:2602.06924`). None evaluates few-shot backbone selection or validation tie-breaking (`MARLA` confirms active use of val worst-class accuracy without group info on a single fixed ERM backbone on full validation sets, with 0 tie analysis).
- **Renggli et al. (2022)** (`W3093475474`, 38 OpenAlex citations): 7 title/abstract matches for `"model selection"`; **0** matches for `"worst-class"`, `"tie-breaking"`, or `"backbone selection"`. Lead *Good Rankings, Poor Choices?* (`P16-C1`, preprint `arXiv:2610.34685`) was verified in `S25`: language-only zero-shot VLM selection with 0 worst-class recall or tie-breaking.
- **Guerin et al. (2024/2025)** (`W4403444354`, 1 OpenAlex citation: *Implicit Modeling for Transferability Estimation of Vision Foundation Models*, `P20-C1`, NeurIPS 2025, `doi:10.52202/085713-1233` = `arXiv:2510.23145`, verified in `S25`: full fine-tuning mean acc/mCA rank correlation, 0 worst-class/ties) and **Shimabucoro et al. (TMLR 2024)** (`W7115433132`, 4 OpenAlex citations): no worst-class tie-breaking study identified.
- **Indexing limit:** OpenAlex title/abstract filters can miss body-text tie discussions and have indexing lag for BMVC 2025 and late-2026 papers; `S25` also encountered OpenAlex HTTP 429 during LAION-C and MMVP citation sweeps (see [source-search-history.md](../../logs/source-search-history.md)).

## Decision and work still required

Keep G1 as the #1 testable candidate inside **D4** (**Hold in D4 pending evidence**, not an established gap; see the authoritative post-`S30` adversarial assessment in [FINAL.md](../../FINAL.md) and full comparisons in [gap-synthesis.md](gap-synthesis.md)). D4.5 is **not passed**: post-`S30` screening (`P50-C1 v2`, `P13-C1` balanced accuracy `+0.9/+1.0 pp`, `P59-C1` *Boundary Mass*, `P60-C1` Marchenko & Somov, `P61`–`P67`, and `P68-C1` `ImageNet-X` `99.9999%` `W = 0` at `m = 4` over 1,000 classes) narrows G1's novelty and exposes the risk that discrete `min` collapses to `Rule B == Rule A`. Human `L4` second-reader verification remains open in [DELEGATES.md §3.1](../../.tmb/DELEGATES.md#31-focused-l4-second-reader-package-for-g1-pre-d45-gate), no application-justified thresholds `delta`/`epsilon` are prespecified, D3–D5 remain unapproved, and pinned VIBES (`6e350f0`) lacks per-image predictions (`P15-C2`). Before advancing G1 to D5, complete the `L4` 5-item review, check `A != B` recurrence near target `K <= 100`, lock `delta`/`epsilon`, and—if approved—collect compact frozen-split per-image predictions keeping an independent test set untouched. The current results are exploratory only.
