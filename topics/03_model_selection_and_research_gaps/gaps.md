# Preliminary research-gap review: validation ties and worst-class recall

**Status:** exploratory review, not a confirmed novelty claim. D4 is not complete: forward citation tracing is incomplete, and the VIBES files contain aggregate scores rather than per-image predictions. No new model experiment was run. Reviewed 24 December 2026.

## Candidate G1

When per-class validation data are scarce and the weakest class matters, under what conditions does choosing a pretrained feature extractor by worst-class recall improve worst-class recall on independent images, and when is the choice determined by tie-breaking?

This is a model-selection question. A useful answer needs to show a decision change and an independent outcome benefit, not merely different rankings.

### Mathematical boundary at one validation example per class

With exactly one validation image per class, each class recall is either zero or one. If any class is wrong, minimum recall is zero; if all are correct, it is one. Therefore, maximizing minimum recall and then breaking ties by mean accuracy selects from the same winning set as maximizing mean accuracy directly. This identity is analytic and requires no GPU experiment. The question is nontrivial only above one validation image per class, where minimum recall can take more values and still be noisy.

### VIBES aggregate CSV reanalysis

The public CSV revision is [`6e350f09ff620b5bf9a1f9363e616b53b21dfe6a`](https://github.com/jorisguerin/vibes-fsl/tree/6e350f09ff620b5bf9a1f9363e616b53b21dfe6a/results). Eight CSV files were recomputed independently, grouping by dataset/shots and classifier. Each group has 1,322 model rows. Top ties were defined by exact equality to the maximum unrounded `score_val_1`. The table in [vibes-ties.csv](vibes-ties.csv) reports the corresponding test-score range.

Twelve of 24 groups have multiple validation-accuracy leaders. For CIFAR-10, 10 shots, logistic regression, 39 models tie at 100% validation accuracy; their test accuracy ranges from 94.18% to 98.80% (4.62 percentage points). For Flowers102, 10 shots, logistic regression, 80 leaders tie; the range is 0.5264 points. The mean test score among the 39 CIFAR-10 leaders is 97.2418%; this is descriptive of this table, not an allowed selection rule because test labels must remain unseen.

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

These ranges are not expected regret, confidence intervals, or estimates for a deployable tie rule. The CSVs have aggregate accuracy, not per-image predictions, so worst-class recall cannot be computed. Files share many models and are not independent studies. The VIBES split/scoring code uses stratification and `random_state=42`; Flowers102 uses a separate index file. A `shots` filename does not guarantee a balanced per-class count. At the pinned revision, some CSVs contain four classifiers although the run configuration enables two. This analysis uses the rows actually present. The VIBES curve helper uses logistic scores as its target even for other classifier comparisons; this table instead uses the same classifier for validation and test columns and does not reproduce that paper curve. See the pinned [helper code](https://github.com/jorisguerin/vibes-fsl/blob/6e350f09ff620b5bf9a1f9363e616b53b21dfe6a/helpers.py#L68) and [export script](https://github.com/jorisguerin/vibes-fsl/blob/6e350f09ff620b5bf9a1f9363e616b53b21dfe6a/extract_all_backbone_performance.py#L31).

## Closest prior work checked

| Work | What it covers | Remaining distinction / caution |
|---|---|---|
| Renggli et al. (2022), [arXiv:2010.06402](https://arxiv.org/abs/2010.06402) | Transfer-model selection and regret, including k-NN and linear evaluation | Broad claims that these selection mechanisms are unstudied are unsupported. Check exact target, candidate set, and budget before claiming distinction. |
| Agostinelli et al. (2022), [arXiv:2204.01403](https://arxiv.org/abs/2204.01403) | Transferability estimators compared across ranking criteria | Ranking conclusions change with the metric; do not treat one correlation measure as universal. |
| Guerin et al. (2025), [BMVC paper](https://bmva-archive.org.uk/bmvc/2025/assets/papers/Paper_788/paper.pdf) and [VIBES data](https://github.com/jorisguerin/vibes-fsl) | Efficient backbone search under limited data and time | Does not report minimum-class recall in the checked comparison. CSVs lack per-image outputs. |
| Jin et al. (2026 v1), [arXiv:2610.27029](https://arxiv.org/abs/2610.27029) | EGiME uses unlabelled pools to reduce model-ranking mistakes | Uses unlabelled images and a different protocol; comparison is not direct. |
| Yang et al. (2023), [PMLR paper](https://proceedings.mlr.press/v202/yang23s.html) | Directly evaluates model selection by worst-class accuracy when validation attributes are unavailable. Table 5 reports an average test worst-group accuracy difference of −1.8 for max worst-class accuracy versus −15.0 for max overall accuracy, relative to the oracle. | This directly rules out a broad claim that worst-class validation selection is unexplored. The narrower possible distinction is finite-sample ties and prespecified tie-breaking for pretrained-feature selection; exact overlap in candidate pools, validation budgets, and tie handling still needs checking. |
| Shimabucoro et al. (2023), [arXiv:2307.02732](https://arxiv.org/abs/2307.02732) | Few-shot validation procedures including hold-out and LOO-CV | Reported CIFAR-FS values differ (71.65% vs 73.29%); final TMLR evaluator work has not been fully reconciled. |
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

**G3 · Calibration on LAION-C.** Deferred. [Model selection and calibration](https://arxiv.org/pdf/2307.08187), [LAION-C benchmark](https://proceedings.mlr.press/v267/li25x.html), and [calibration under shift](https://arxiv.org/pdf/2507.07780) cover substantial adjacent ground. Changing the image set alone is not a clear contribution. Check duplicates across corruption levels and how class probabilities are aggregated.

## Decision and work still required

Keep G1 as a testable candidate, not an established gap. D4.5 is not passed: two independent sources directly measuring the exact tie-breaking effect in this configuration have not been found; forward citation tracing is incomplete; VIBES lacks per-image predictions. Before deciding whether to pursue G1, obtain predictions with labels, image IDs, splits, and model IDs over multiple label resamples. Use a separate independent test set for new validation. The current results are exploratory only.
