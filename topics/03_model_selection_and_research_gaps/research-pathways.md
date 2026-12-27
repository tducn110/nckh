# Unified Research Gap Synthesis & Actionable Research Entry Pathways

**Date:** 27 December 2026
**Project state:** `D1`–`D2` complete (first pass); `D3.1`–`D3.4` primary source tables verified in `notes/evidence.csv` (`P40-C1`–`P43-C1`; remaining D3 architecture/scaling comparisons and real-device latency audit remain open); `D4` screening and `S27` arXiv counterevidence audits complete across **63 verified repository rows** (`P01-C1`–`P52-C1`, including multi-claim `-C1/-C2/-C3` entries). A separate local Dec 26 k-NN compression track lives in gitignored folders (**25 rows** `E01`–`E25` in `tasks/task2612/evidence.csv` plus **3 supplemental notes** `N01`–`N03` in `tasks/task2612_3/research-gap.md`, not yet promoted into `notes/evidence.csv`).
**Verification & approval caveat:** `S21`–`S27` (`P16`–`P52`) are **single-reviewer screened** (`[Open/Unverified]` human second-reader sign-off remains open in `.tmb/DELEGATES.md`); all novelty clearances are provisional pending independent human verification. An automated **EGM Goldfish adversarial review** (3 independent fresh-context reviewers) was completed and resolved in Section 6. **Gate D4.5 is NOT passed; 0 GPU or CPU model experiments have been executed.**

---

## 0. Project Framing, Governance Tiers, and Notation Glossary

### 0.1 Common Research Spine & Governance Tiers

Every candidate gap in this repository examines the same core scientific question across four stages of the supervised single-image classification pipeline: **where does an aggregate metric hide class-specific, shift-specific, or resource-specific decision failures, and which lightweight rule reliably prevents them?**

```text
[Stage 1: Backbone Selection]  --->  [Stage 2: Abstention & Conformal Safety]
      Pathway A (G1)                          Pathway B (G6)
                                                   |
[Stage 4: Memory Compression]  <---  [Stage 3: Online Shift Adaptation]
  Pathway D (XG01+XG03/XG02)                  Pathway C (G7)
```

Per [PLAN.md](../../.tmb/PLAN.md) (§1, §5, §7), candidates belong to **three strictly separated governance tiers** that must never be conflated:
- **Tier 1 — In-Scope Repository Core (`G1`–`G5`, historical seeds `H1`–`H2`):** Inside the currently approved `D1`–`D4` repository scope; requires no `PLAN.md` §7 scope-expansion vote.
- **Tier 2 — Proposed 2025–2026 Frontier Expansion (`G6`–`G8`):** Strictly within image processing and image classification (no detection, segmentation, or video), but **blocked on explicit `PLAN.md` §7 scope-expansion sign-off** before entering `D5`.
- **Tier 3 — Local Dec 26 k-NN Compression Track (`XG01`–`XG05`):** Exploratory local study (`tasks/task2612*`); **out-of-ledger / deferred** until missing source files (`runs.csv`, `X1_X2.html`) are recovered, verified claims enter `notes/evidence.csv`, and unread OpenReview prior art is audited.

**Uniform Execution Gate (applies identically to all four pathways):**
`Step 1: Zero-GPU Checks & Human 2nd Reader -> Step 2: Select <=1 Pathway (+ PLAN.md §7 Sign-Off if Tier 2/3) -> Step 3: Lock D5 Proposal (proposal.md) -> Step 4: Pilot-0 Falsification Run -> Step 5: Full Study or Stop`
No GPU or CPU model experiment runs prior to Step 3 approval.

### 0.2 Notation, Epistemic Tags, and Acronym Glossary

- **Epistemic tags (used in evidence tables and key claims):** `[Reported]` = printed in a checked primary source; `[Recalculated]` = independently recomputed from tables/CSVs; `[Audited]` = verified from full PDF, git tree, or source code; `[Open/Unverified]` = inaccessible full text, unmeasured variable, or pending human second-reader review.
- **Core acronyms:** **VLM** = Vision-Language Model (e.g., `CLIP` using softmax contrastive loss; `SigLIP` using pairwise sigmoid contrastive loss); **SSL** = Self-Supervised Learning (e.g., `DINOv2`); **OOD** = Out-of-Distribution; **WGA** = Worst-Group Accuracy; **ECE** = Expected Calibration Error ($\downarrow$ lower is better); **TTA** = Test-Time Adaptation; **CP** = Conformal Prediction (**APS** = Adaptive Prediction Sets; **RAPS** = Regularized APS; **Mondrian CP** = disjoint group/class-conditional CP); **LOO-CV** = Leave-One-Out Cross-Validation; **pp** = percentage points.
- **Disambiguated symbols:**
  - $m_{\text{val}}$: labelled validation images per class in Pathway A (`G1`).
  - $m_{\text{cal}}$: labelled target calibration images per class in Pathway B (`G6`).
  - $N_{\text{resamp}}$: number of stratified validation resamples (distinct from class recall $R_c$ and `ImageNet-R`).
  - $\delta$: prespecified minimum practically useful effect size (`pp`) locked *before* viewing test scores.
  - $\alpha$: target conformal miscoverage rate (e.g., $\alpha = 0.10 \Rightarrow 90\%$ coverage) or Type I certification error rate.
  - $K$: number of classes in a task (e.g., $K=2$ for `Waterbirds`, $K=100$ for `CIFAR-100-C`, $K=1000$ for `ImageNet-Sketch`).
  - $\widehat{R}_c(f)$ / $R_c(f)$: validation / test recall of classifier $f$ on class $c$.
  - Pathway D (`XG01`–`XG03`): baseline full classifier $f_0$, compressed candidate $f$, max per-class net recall drop $D(f) = \max_c [R_c(f_0) - R_c(f)]$, allowed drop threshold $\tau$ (`pp`), labeling budget $q$ (unique labelled images), memory cap $B$ (serialized bytes), candidate grid $G$ (`dim` vs `joint`), opportunity indicator $A_G \in \{0,1\}$ (whether $G$ contains any model fitting $B$ with $D(f) \le \tau$ on an unseen batch), selection success $S_G \in \{0,1\}$ (whether the policy selects such a model within $q$ labels), miss rate $M_G = A_G - S_G$, and paired mean difference $\Delta S = \Delta A - \Delta M$ (`joint` minus `dim`).

---

## 1. Verified `D3.1`–`D3.4` Primary Tables (`S27` Audit)

All four planned mechanism tables in [PLAN.md §4](../../.tmb/PLAN.md#4-d3--why-cnns-and-what-changed-later) were verified directly against their primary arXiv PDFs (`P40-C1`–`P43-C1`). Remaining D3 tasks (shifted-stroke walkthrough, VGG/Inception/DenseNet/MobileNet/EfficientNet/ViT scaling tables, and real-device latency boundaries) remain open.

| Check | Primary Source & Location | Verified Result (`[Reported]` / `[Recalculated]`) | Confound & Link to Downstream Pathways |
|---|---|---|---|
| **D3.1** Representation | Bruna & Mallat (2012/2013), `arXiv:1203.1513v2`, Table 4 p. 13 (`P40-C1`) | MNIST `60k` + RBF SVM error ($\downarrow$): pixels `1.4%`, Windowed Fourier `0.8%`, order-1 scattering `0.62%`, order-2 scattering `0.43%` (`-0.97 pp` vs pixels; ConvNet `0.53%`). **Exception at `300` imgs:** order-1 scattering SVM `8.0%` is worse than Windowed Fourier `7.4%` (`+0.6 pp`). | Representation gains depend on sample size and order; motivates low-shot regime checks (`G1`, `XG02`). |
| **D3.2** Decision rule | Same table + §4.2 Eq. 19 p. 11, Table 6 p. 12 (`P40-C2`) | Holding order-2 scattering fixed, `PCA affine - SVM` error is negative from `300` (`-0.90 pp`) through `10k` (`-0.12 pp`), then **flips sign** at `20k` (`+0.21 pp`) through `60k` (`+0.27 pp`). | Classifier rank flips with $N$ and feature normalization (USPS PCA shifts `2.6%` supremum $\to$ `2.3%` std-dev, Table 6); motivates `G1`/`XG03` normalization lock. |
| **D3.3** Architecture | He et al. (CVPR 2016), `arXiv:1512.03385`, Table 2 & Fig. 4 p. 5 (`P41-C1`) | ImageNet 10-crop val top-1 error ($\downarrow$, Option A zero-padded shortcuts = 0 extra params): 18-layer plain `27.94%` vs ResNet `27.88%` (`0.06 pp`); 34-layer plain `28.54%` vs ResNet `25.03%` (`3.51 pp`). | Training curves isolate optimization difficulty vs overfitting; single run gives no seed variance. |
| **D3.4a** Recipe | Liu et al. (CVPR 2022, ConvNeXt), `arXiv:2201.03545`, §2.1 p. 3 (`P42-C1`) | Standard ResNet-50 ImageNet-1k top-1 accuracy ($\uparrow$) jumps `76.1%` $\to$ `78.8%` (`+2.7 pp`) from modernized 300-epoch recipe alone (AdamW, Mixup, CutMix, RandAugment, Random Erasing, Stochastic Depth, Label Smoothing). | Multiple recipe factors confound cross-paper architecture claims; requires frozen-split controls across all pathways. |
| **D3.4b** Evaluator reversal | Oquab et al. (TMLR 01/2024, DINOv2), `arXiv:2304.07193`, Table 1 p. 8 (`P43-C1`) | ViT-Large (ImageNet-22k) evaluated on ImageNet-1k ($\uparrow$): `+LayerScale & Stochastic Depth (0.4)` moves k-NN `74.5%` $\to$ `75.4%` (`+0.9 pp`) while linear probe drops `83.2%` $\to$ `82.0%` (`-1.2 pp`). Three other rows also flip (`+128k prototypes`: k-NN `+1.2` / linear `-0.1 pp`; `+SwiGLU`: `-0.2` / `+0.6 pp`; `+Untying heads`: `+0.3` / `-0.2 pp`). | Proxy evaluators disagree on sign; directly motivates explicit selector-vs-deployed-outcome evaluation (`G1`, `G2`). |

---

## 2. Unified Post-`S27` Gap Landscape & `PLAN.md` §5 Decision Table

Across all 15 screened items (`G1`–`G8`, `H1`–`H2`, `XG01`–`XG05`), **four active contenders** remain (one per governance tier/track, with strict tier separation), while **11 items** are supporting diagnostics, backups, or deferred.

### 2.1 Four-Column `PLAN.md` §5 Candidate Decision Table (Active Contenders)

| Candidate & Governance Tier | 1. Does the problem recur? | 2. What remains unanswered vs closest work? | 3. Whose decision changes & unit cost? | 4. Can it be tested? & Post-`S27` Verdict |
|---|---|---|---|---|
| **G1** *(Tier 1 · In-Scope #1)* — Low-shot worst-class recall & validation ties | **Partial `[Reported]` + `[Recalculated]`:** `P06-C1` (Csurka 2004: overall error drops `13 pp` while phone recall drops `15 pp`), `P13-C1` (Yang 2023), `P15-C1` (12/24 VIBES groups tie, test spread up to `5.22 pp`), `P50-C1` (Deng Oct 2026: skewed worst-class val noise). Worst-class tie rate on frozen pools still `[Open/Unverified]`. | **0 direct overlaps (`[Audited]` single-reviewer):** `SubpopBench` (`P13-C2`, 0 tie analysis, large val checkpoints), `Shimabucoro TMLR 2024` (`P14-C1`, 0 tie analysis), `MARLA` (`P19-C1`, single backbone), `ITM` (`P20-C1`, full-FT mean acc), `S27-14` (0 arXiv hits). Unanswered: `B - A` vs `B - C` decomposition vs continuous worst-class loss & LOO-CV at $m_{\text{val}} \in \{2,4,8\}$. | ML engineer picking 1 frozen backbone under scarce labels when weakest-class errors are costly (defect/rare-class triage). **Unit:** paired test worst-class recall (`pp`) vs prespecified $\delta$. | Public non-saturated datasets (`CIFAR-100`, `FGVC-Aircraft`, `DTD`) + frozen `timm`/HF backbones resolve `P15-C2` (0 per-image predictions in VIBES). **Verdict: Hold pending D5 lock & human 2nd reader (Top In-Scope Contender).** |
| **G6** *(Tier 2 · Proposed §7 Expansion #1)* — Selective abstention & label-scarce class-tail conformal safety in shifted VLMs | **Yes `[Reported]`:** `P27-C1` (Sharma & Dutta ECCV'26 W: `0.00` worst-class cov on ImageNet-Sketch across 4 CP methods; `11%` of SigLIP-so400m classes `<0.70`), `P28-C1` (Sahoo Oct 2026: `2.5–5.5x` Waterbirds abstention gap), `P30-C1` (`CALCoDe`), plus historical anchor `P03-C3` (LeCun 1989). | **Narrowed against 4 closest works (`[Audited]`):** `SCRC` (`P44-C1`, IID ResNet marginal CRC only), `Kandinsky CP` (`P45-C1`, i.i.d./known density ratio & $O(\lvert\mathcal{Y}\rvert T_{\text{qr}})$ test QR), `CALCoDe` (`P30-C1`, needs 4 disjoint labeled partitions on small-$K$ medical tasks), `PCC` (`P31-C1`, ID supervised heads only). Unanswered: shifted/few-shot VLMs at $m_{\text{cal}} \le 5$ jointly bounding worst-class accepted coverage AND per-class abstention rate. | Triage/safety team deploying VLMs with human-review reject option. **Units:** worst-class accepted coverage (`pp`), min per-class acceptance rate (`pp`), abstention-rate gap (`pp`), mean set size. | Public VLMs (`CLIP`, `OpenCLIP`, `SigLIP`) + multi-class shifted benchmarks (`CIFAR-100-C`, `ImageNet-R`) + `Waterbirds` (abstention-only); 1 consumer GPU. **Verdict: Blocked on `PLAN.md` §7 scope sign-off & D5 lock (Top Expanded Contender).** |
| **G7** *(Tier 2 · Proposed §7 Expansion Co-#1)* — Unlabeled Adapt-vs-Keep gating + ECE/worst-class guardrails in VLM-TTA | **Yes `[Reported]` across 5 peer-reviewed venues:** `P32-C1` (`TTA-VLM` NeurIPS'25 D&B: 12/12 degrade CLIP ECE `+5.46` to `+46.88 pp`; 7/8 episodic hurt SigLIP fine-grained), `P33-C1` (`UnInfo` TMLR), `P34-C1` (`LMR` ACM MM'26), `P47-C1` (`TTABC` NeurIPS'26: *"no silver bullet across shifts"*; `R-TPT 4.54%`, `BCA 3.93%` on IN-C; unreset online TPT collapses `<10% -> 3%`). | **ArXiv checked (`[Audited]`): `L-TTA` unread (`[Open/Unverified]`):** `CLIPTTA` (`P46-C1`, NeurIPS'25, `IN-C 41.1%`) and `TTABC` (`P47-C1`, NeurIPS'26) have 0 whole-word mentions of ECE, worst-class, SigLIP, gating, or stopping. `ORDER11` (`P35-C1`) is CNN-only supervised RF. **Open:** ICLR 2026 `L-TTA` (`O1`, OpenReview-gated) must be read before claiming novelty. | Edge/sensor vision engineer deciding whether to enable, keep zero-shot, or reset online VLM-TTA on unknown streams. **Units:** ECE delta (`pp`), worst-class/bottom-5% recall (`pp`), accuracy regret vs oracle (`pp`). | Public codebases (`tta-vlm`, `uninfo`, `TTABC`, `CLIPTTA`) + `CIFAR-100-C` + clean fine-grained (`Flowers102`/`FGVC-Aircraft`); 1 GPU. **Verdict: Deferred pending ICLR 2026 `L-TTA` PDF audit (`O1`) & `PLAN.md` §7 sign-off.** |
| **XG01** (+`XG03`/`XG02`) *(Tier 3 · Local Dec 26 Track)* — Constrained k-NN compression & active verification | **Partial `[Reported]` + `[Open/Unverified]`:** Dec 26 user summary reports 2/15 lighter `joint` pairs at `5 pp` both failing unseen batch, but source files (`runs.csv`, `X1_X2.html`) are absent from repo and `dim-4` vs `joint-20` confounds grid size with prototype selection. | **Broad claims solved; narrow stopping unread (`[Open/Unverified]`):** `ProtoNN` (`E02`), `Pareto Testing` (`E07`), `GuideBO` (`E08`), `Kuboyama 2026` (`E09`), `ALT-MAS` (`N01`), `PPAT` (`N03`) cover joint compression and active testing. Narrow opportunity-vs-miss ($\Delta S = \Delta A - \Delta M$) remains open, but ICLR 2027 `Certified Stopping` (`O2`, OpenReview-gated) is unread. | Edge/embedded engineer verifying compressed k-NN models under hard byte ceiling $B$ and paid labeling budget $q$. **Units:** paired feasible-selection success $\Delta S$ (`pp`), unique labels $q$, serialized bytes $B$. | `XG03`/`XG02` are CPU-executable immediately once approved; `XG01` requires recovering `runs.csv`, promoting verified rows to `notes/evidence.csv`, and grounding real $B$ & labeling cost. **Verdict: Out-of-Ledger / Deferred pending `O2` PDF audit, `runs.csv`, & evidence promotion.** |

### 2.2 Status of the Remaining 11 Items (Supporting, Backup, and Deferred)

- **Supporting Mechanistic Diagnostics (inside Tier 3 / Pathway D):** `XG02` (neighbor overlap vs vote margin vs decision flip; `NCA`, `SqueezeFit`, `RAE` cover parts) and `XG03` (ordering of PCA vs prototype selection; 4-branch refit-vs-geometry control).
- **Narrowed Backup (Tier 1 #2):** `G4` (downstream small-budget data curation vs backbone selection for WGA). Pretraining-scale version is solved by Sarridis et al. (`P21-C1`, ACM MM 2026); `S27` added downstream pruning papers (`P48-C1` ICLR'25, `P49-C1` `RCAP`), frozen-backbone head-reuse auditing (`P50-C1`), and TMLR'25 OOD selection (`P51-C1`). Cross-modality cost equivalence (human curation vs compute search) remains hard to defend.
- **Deferred / Evaluation Lenses (8 items):** `G2` (k-NN vs linear probe regret — overlaps Renggli `P11-C1` & VIBES `P09-C1`); `G3` (LAION-C ECE — shift calibration thoroughly mapped by 2025 TMLR benchmarks `P51-C1`, `P52-C1` & NeurIPS'26 `CDIM` `P25-C1`); `G5` (DINOv2+CLIP fusion — crowded by NeurIPS'26 `CDIM` `P25-C1` & $A^2$ `P26-C1`); `G8` (single-label vs multi-label distortion — heavily covered by `P36-C1`, `P37-C1` with private `ReGT` labels); `H1`/`H2` (unscreened D1–D2 seeds; `H2` evolved into `G6`); `XG04` (class-adaptive k-NN quota — defer until recurring weak class appears); `XG05` (full-lifecycle break-even cost — retain as deployment evaluation lens).

---

## 3. Four Concrete Research Entry Pathways (Executable Only After Uniform Gate Approval)

Each pathway below defines a minimal, falsifiable `Pilot-0` study (`ponytail` discipline: smallest complete design capable of decisively confirming or killing the hypothesis). **No `Pilot-0` code runs until Step 3 (`D5` `proposal.md` approval) is completed.**

### Pathway A (`G1` · Tier 1 In-Scope #1): Worst-Class Recall & Discrete Validation Ties in Low-Shot Backbone Selection

- **Research Question:** On non-saturated multiclass benchmarks under scarce per-class validation data ($m_{\text{val}} \in \{2, 4, 8\}$), does selecting a frozen pretrained vision backbone by max worst-class recall with mean-recall tie-breaking (`Rule B`) improve paired out-of-sample worst-class recall over max mean-recall (`Rule A`), uniform tie-breaking (`Rule C`), continuous worst-class validation loss (`Rule E`), and LOO-CV / full-data retraining comparators?
- **Falsifiable Hypothesis:** Discrete recall on $m_{\text{val}} \in \{2, 4, 8\}$ takes only $m_{\text{val}}+1$ levels, creating frequent top ties in $\min_c \widehat{R}_c$; thus tie-breaking (`B - C`) dominates `Rule B` at $m_{\text{val}} = 2, 4$, whereas continuous worst-class loss (`Rule E`) or LOO-CV eliminates discrete tie noise without extra labels.
- **Pilot-0 Protocol (Post-D5 Approval; ~2h 1-GPU embedding cache + minutes on CPU):**
  1. **Non-Saturated Benchmarks & Hygiene:** Primary task: **`CIFAR-100`** ($K=100$, 100 test imgs/class; avoids `CIFAR-10` 95%+ saturation). Secondary unpooled tasks: **`FGVC-Aircraft`** or **`DTD`** (fine-grained/texture class asymmetry where backbones genuinely trade off weakest-class vs mean recall). Keep `CIFAR-10` strictly as a sanity/ceiling reference. Run exact + perceptual hash (`phash`) duplicate checks across train/val/test before fitting.
  2. **Frozen Pool & Fair Feature Standardization:** Lock 8 diverse public checkpoints (`timm`/HuggingFace: `convnext_base`, `vit_base_patch16_224`, `dinov2_vitb14`, `dinov2_vitl14`, `CLIP ViT-B/16`, `CLIP ViT-L/14`, `SigLIP ViT-B/16`, `resnet50`). Standardize features **strictly on each training fold** ($L_2$-normalization + train-fold `StandardScaler`) so one fixed $L_2$-regularized logistic regression solver does not penalize incompatible embedding norms unevenly.
  3. **Fixed Splits, Retraining Control, and Compact Output Schema:** Fit linear probes across 5 stratified training splits (e.g., 10 shots/class), evaluate $N_{\text{resamp}} = 200$ nested validation resamples ($m_{\text{val}} \in \{1, 2, 4, 8\}$), **and** include the `PLAN.md` §6 mandatory control that retrains the selected backbone's linear head on all $10 + m_{\text{val}}$ labels (alongside LOO-CV over the combined $10 + m_{\text{val}}$ pool, per `P14-C1`). Save per-image predictions (`dataset, split_id, replicate_id, m_val, model_id, image_id, true_label, pred_label, max_prob, true_class_prob`) — directly closing `P15-C2`.
  4. **Locked Comparators & Tie Rules:**
     - `Rule A`: max validation mean recall (uniform expectation over any remaining ties).
     - `Rule B`: max validation min-class recall; break ties by validation mean recall (uniform expectation over remaining secondary ties).
     - `Rule C`: max validation min-class recall; exact uniform expectation over all tied leaders (no Monte Carlo noise, no prediction ensembling).
     - `Rule D`: max mean recall of bottom-20% classes.
     - `Rule E` *(continuous control)*: min worst-class validation cross-entropy loss $\max_c \widehat{\text{CE}}_c$ (and Brier score) — zero discrete ties even at $m_{\text{val}} = 2$.
     - *Unit assertion:* At $m_{\text{val}} = 1$ (balanced classes, identical secondary tie-break), verify `Rule B == Rule A` identically across every replicate before viewing test results.
  5. **3-Way Statistical Rule & True Kill-Gate (`PLAN.md` §6):** Prespecify practical threshold $\delta$ (e.g., $\delta = 1.5\text{ pp}$, locked with advisor before viewing test scores). Estimate nested train+val+test uncertainty (not $1/\sqrt{N_{\text{resamp}}}$ Monte Carlo width alone): `LB > delta` = meaningful gain; `UB < delta` = insufficient effect; CI crosses $\delta$ = unresolved. **Kill-Gate:** Drop discrete `Rule B` as a method claim if continuous `Rule E` or LOO-CV eliminates tie noise and outperforms `Rule B` by $\ge \delta$, or if the backbone pool exhibits zero worst-class vs mean-recall rank disagreement.

---

### Pathway B (`G6` · Tier 2 Proposed §7 Expansion #1): Selective Abstention & Label-Scarce Class-Tail Conformal Safety for Shifted VLMs

- **Research Question:** Under distribution shift and scarce target calibration ($m_{\text{cal}} \in \{0, 1, 2, 5\}$ labels/class) on frozen or few-shot adapted VLMs (`CLIP`, `OpenCLIP`, `SigLIP`), can geometry/density-aware abstention coupled with text-embedding-regularized class-tail conformal calibration simultaneously raise worst-class accepted coverage (`pp`) AND maintain a minimum per-class acceptance floor while bounding abstention disparity (`pp`)?
- **Exact Narrowing vs Closest Work (`P30`, `P31`, `P44`, `P45`):** Unlike `SCRC` (`P44-C1`, IID marginal CRC), `Kandinsky CP` (`P45-C1`, i.i.d. or known density ratio with $O(\lvert\mathcal{Y}\rvert T_{\text{qr}})$ test QR), `CALCoDe` (`P30-C1`, 4 disjoint labeled partitions on small-$K$ medical tasks), and `PCC` (`P31-C1`, ID supervised classifier heads), `G6` targets shifted multi-class VLMs under $m_{\text{cal}} \le 5$ where disjoint 4-way target splitting starves rare classes.
- **Pilot-0 Protocol (Post-§7 Scope Sign-Off & Post-D5 Approval; 1 consumer GPU):**
  1. **Decoupled, Non-Degenerate Benchmarks:**
     - *Selective abstention disparity only:* **`Waterbirds`** ($K=2$, test groups `642–2,255`; binary task is **excluded** from multi-class conformal set-size evaluation where size $>1$ trivially equals $100\%$ of $K$).
     - *Multi-class shifted conformal + abstention safety:* **`CIFAR-100-C`** ($K=100$, 100 test imgs/class) and **`ImageNet-R`** ($K=200$, multi-domain; inspect exact per-class counts without silently dropping tail classes `<35`, which would introduce survivorship bias into worst-class metrics; report exact `min n_c` transparently).
  2. **Strict Disjoint Partitioning (Zero Calibration Leakage):** Lock disjoint splits for (a) source/few-shot adaptation (if adapted), (b) abstention-threshold fitting, (c) conformal calibration ($m_{\text{cal}}$), and (d) untouched evaluation — OR use transductive exchangeability-preserving `SCRC-T` correction when $m_{\text{cal}}$ is too small to split further. Never fit abstention threshold, smoothing weights, and conformal quantiles on the same target labels.
  3. **Mandatory Baselines (No Omitted Competitors):** `Split-CP` (APS/RAPS), `Source-Mondrian CP`, `Conf-OT` (`P29-C1`), `SCRC-I/T` (`P44-C1`), `CALCoDe`-style partitioned gating (`P30-C1`, where label count permits), `PCC` text-embedding geometry analogue (`P31-C1`), `Max-Logit` & `Softmax-Margin` abstention (`P28-C1`), and `Oracle Target-Mondrian` (upper bound).
  4. **Anti-Gaming `AND` Stop Gate:** At target $\alpha = 0.10$ and fixed `80%` overall acceptance, require **ALL THREE**: (i) close a prespecified fraction (e.g., $\ge 25\%$) of the `best non-oracle baseline -> Oracle Target-Mondrian` gap in worst-class accepted coverage, (ii) enforce a hard **minimum per-class acceptance rate** (e.g., $\ge 50\%$ accepted per class — preventing trivial 100%-hard-class abstention that makes worst-class accepted coverage `N/A`), and (iii) keep mean set size $\le$ matched baseline budget.

---

### Pathway C (`G7` · Tier 2 Proposed §7 Expansion Co-#1 — Deferred Pending `O1` `L-TTA` Audit): Unlabeled Adapt-vs-Keep Gating in Online VLM-TTA

- **Prerequisite Gate (Zero GPU):** Before advancing `G7` to `D5`, a team member must manually download and audit ICLR 2026 **`L-TTA`** (Wang et al., `O1`, OpenReview-gated) to confirm it does not already solve unlabeled `Adapt-vs-Keep` gating or `SigLIP` ECE control.
- **Research Question:** On unlabeled mixed streams spanning clean fine-grained domains, image-processing corruptions (`CIFAR-100-C`/`ImageNet-C`), and Dirichlet temporally correlated streams for `CLIP` and `SigLIP`, can a lightweight unlabeled gate (evaluated strictly out-of-distribution via leave-corruption-family-out and cross-backbone holdout) decide **Adapt vs Keep Zero-Shot vs Reset** to bound ECE blow-up (`pp`) and worst-class / bottom-5% recall collapse (`pp`)?
- **Pilot-0 Protocol (Post-`O1` Audit, Post-§7 Sign-Off, & Post-D5 Approval; 1 consumer GPU):**
  1. **Dual-Regime Testbed:** Include **both** corrupted streams (`CIFAR-100-C`, IID + Dirichlet correlated streams) **and** clean fine-grained tasks (`Flowers102` / `FGVC-Aircraft`), because `P32-C1` (`TTA-VLM`) shows `7/8` episodic TTA methods hurt `SigLIP` on clean fine-grained data where visual-norm activation drift is absent.
  2. **Zero-Leakage Calibration & Meta-Gate Controls:** Separate **source-fitted Temperature Scaling (`TS`)** (legal unlabeled baseline, calibrated on clean source validation) from **target-fitted `TS`** (oracle upper bound only — never treated as an unlabeled method). Any trainable gate parameter or `ORDER11`-style Random Forest (`P35-C1`) MUST be evaluated under **leave-corruption-family-out** and **cross-dataset/cross-backbone** holdout.
  3. **Class-Prior-Aware Collapse Detection:** Evaluate false-trigger rates on non-collapsing Dirichlet correlated streams (where true label concentration lowers batch prediction entropy legitimately without model collapse). Track `ECE` ($\downarrow$), **worst-class recall** AND **bottom-5%/bottom-10% class recall** ($\uparrow$, reducing extreme-value variance on 100-class streams), and mean-accuracy regret vs oracle `Adapt/Keep`.
  4. **Concrete Numeric Kill-Gate:** Drop `G7` immediately if `CLIPTTA` (`P46-C1`) or `LMR` (`P34-C1`) paired with legal source-fitted `TS` already keeps ECE degradation $< +3\text{ pp}$ and bottom-5% / worst-class recall drop $< 2\text{ pp}$ on `SigLIP` across both clean fine-grained and Dirichlet-corrupted streams.

---

### Pathway D (`XG01` + `XG03`/`XG02` · Tier 3 Local Dec 26 Track — Out-of-Ledger / Deferred): Constrained k-NN Compression & Active Verification

- **Prerequisite Gates (Zero GPU):** (1) Manually inspect OpenReview-gated ICLR 2027 **`Certified Stopping for Active Model Selection`** (`O2`); (2) recover missing `runs.csv` and `X1_X2.html` (or explicitly declare fresh-rebuild scope); (3) promote key verified claims from `tasks/task2612/evidence.csv` (`E01`–`E25`) and `tasks/task2612_3/research-gap.md` (`N01`–`N03`) into `notes/evidence.csv`; (4) lock a real byte-accounting boundary for cap $B$ (either **pre-embedded vector-DB index bytes** excluding an upstream shared encoder, OR **total end-to-end encoder + PCA basis + k-NN bank bytes** — never claiming a 300 MB CLIP encoder fits a 100 KiB edge device).
- **Inline Mechanistic Definitions (Standing Alone Without External Scripts):**
  - **Opportunity-vs-Miss Identity (`XG01`):** For candidate grid $G \in \{\text{dim}, \text{joint}\}$, $A_G = 1$ iff $G$ contains at least one model fitting $B$ with $D(f) \le \tau$ on the unseen batch; $S_G = 1$ iff the policy selects such a model within $q$ labels; $M_G = A_G - S_G$ is the missed-opportunity indicator. Averaging over paired batches yields $\Delta S = \Delta A - \Delta M$ (`joint` minus `dim`): even when nested grids force $\Delta A \ge 0$, selection misses ($\Delta M > \Delta A$) can make $\Delta S < 0$.
  - **Unknown-Denominator Counterexample:** Suppose 19 confirmed images of class $c$ contain 1 net lost correct prediction, and 1 unlabelled image has identical predictions from $f_0$ and $f$. If its true label is $c$, loss is $1/20 = 5.0\%$ (pass at $\tau = 5\text{ pp}$); if not $c$, loss is $1/19 \approx 5.26\%$ (fail). Thus agreement points still affect exact recall certification whenever true class totals $N_c$ are unknown (`tasks/task2612/check.py` verifies exact linear bounds across 243 cases).
  - **Neighbor-Overlap vs Vote-Margin Invariance (`XG02`):** Let $K_i, K'_i$ be the top-$k$ neighbor ID sets before and after compression, with overlap $\lvert K_i \cap K'_i \rvert / k$. In unweighted $k$-NN, changing $r$ neighbor IDs reduces the top-1 vs top-2 vote margin by at most $2r$; hence initial margin $> 2r$ guarantees the predicted class is unchanged, whereas two models with identical $2/3$ overlap can either preserve or flip the winner depending on which neighbor label changes.
- **Pilot-0 Protocol (Post-Prerequisites & Post-D5 Approval; CPU-only):**
  1. **Step 1 (`XG03` 4-Branch Mechanism Matrix):** Fix prototype selector (test `farthest-first` and `class-balanced k-medoids` separately), $k$, distance metric, and train-fold scaling. Run 4 distinct branches + Control on `MNIST` (raw pixels) and `CIFAR-10` (explicitly bounded index-only or lightweight HOG/CNN features):
     - `Branch 1`: select prototype IDs in original feature geometry; classify with full-train PCA basis (baseline).
     - `Branch 2`: select prototype IDs after full-train PCA; classify with same full-train PCA (`Branch 2 - Branch 1` isolates ID shift from projection).
     - `Branch 3`: freeze `Branch 1`'s exact IDs; refit PCA (mean + basis) on subset (`Branch 3 - Branch 1` isolates refit effect).
     - `Branch 4`: freeze `Branch 2`'s exact IDs; refit PCA on subset (`Branch 4 - Branch 2` checks refit on second bank).
     - `Control`: fixed random IDs projected before vs after indexing (must match identically up to floating-point tie checks).
  2. **Step 2 (`XG02` Diagnostic):** Test whether `overlap + vote margin` predicts `correct -> wrong` flips per class better than `margin` alone at matched label count.
  3. **Step 3 (`XG01` Constrained Selection):** Compare equal-count (`dim-M` vs `joint-M`) and nested grids at matched serialized bytes using disagreement-aware importance-weighted estimators (keeping uniform random as baseline), explicit Type I risk $\alpha$, and separate `known N_c` vs `unknown N_c` modes.
  4. **Hard Stop Criteria:** Stop active-search development if (a) `dim` alone already satisfies $D(f) \le \tau$ within byte cap $B$, (b) `Certified Stopping` (`O2`) already solves the exact stopping problem, or (c) the simple baseline *"expand to `joint` only when `dim` fails to satisfy $D(f) \le \tau$ within $B$"* matches adaptive search within the prespecified margin.

---

## 4. Compact Decision Matrix & Mutually Exclusive Day-1 Decision Tree

### 4.1 Side-by-Side Comparison Matrix

| Criterion | Pathway A (`G1` · Tier 1) | Pathway B (`G6` · Tier 2) | Pathway C (`G7` · Tier 2) | Pathway D (`XG01`+`XG03` · Tier 3) |
|---|---|---|---|---|
| **Gate Status** | In-scope; needs D5 + 2nd reader | Needs `§7` + D5 + 2nd reader | **Deferred** (`O1` `L-TTA` + `§7` + D5) | **Out-of-ledger** (`O2`, `runs.csv`, CSV) |
| **Compute Need** | 1 GPU (~2h cache) $\to$ CPU | 1 consumer GPU (cached logits) | 1 consumer GPU (online streams) | CPU-only (`XG03`/`XG02`/`XG01`) |
| **Strongest Asset** | 0 overlaps (`S1`–`S27`), airtight scope | Highest top-venue ceiling; `P03` lineage | 5 peer-reviewed 2025–26 anchors + code | Deep classical ML mechanism clarity |
| **Primary Kill Risk** | Continuous loss (`Rule E`) or LOO-CV solves ties | Large set size or `<50%` min-class accept | Source-TS + `CLIPTTA`/`LMR` eliminate harm | `O2` overlap or free labels kill motivation |

### 4.2 Day-1 Pre-Meeting Zero-GPU Checklist (Complete Before Team Vote)

1. Assign one human **second reader** (`tducn`, `Tony`, or `Ân`) in `.tmb/DELEGATES.md` to verify the anchor rows of the leading pathway (`P13`–`P20`, `P50` for `G1`; `P27`–`P31`, `P44`–`P45` for `G6`; `P32`–`P35`, `P46`–`P47` for `G7`).
2. Download and inspect the two browser-gated OpenReview PDFs (`O1`: ICLR 2026 `L-TTA` if considering `G7`; `O2`: ICLR 2027 `Certified Stopping` if considering `XG01`).
3. Verify exact per-class test counts on `ImageNet-R` / `ImageNet-Sketch` (if considering `G6`) or locate `runs.csv` + real byte cap $B$ (if considering `XG01`).

### 4.3 Mutually Exclusive Decision Tree (Pick At Most ONE Primary Pathway)

1. **Q1 — Are we required to stay strictly inside the currently approved repository scope (no `PLAN.md` §7 scope expansion) OR do we want the lowest-GPU, fastest path to a first defensible paper?**
   - **YES $\to$ Choose Pathway A (`G1`).** *(Fallback if `Rule E`/LOO-CV kills discrete ties in Pilot-0: escalate to Q2.)*
2. **Q2 (Only if Q1 = NO and the team + advisor approve a `PLAN.md` §7 scope expansion with 1 consumer GPU) — Is the advisor's priority formal safety/abstention guarantees (direct modern extension of `P03` LeCun 1989 rejection curves) OR online edge corruption adaptation?**
   - **Safety / Abstention / Conformal $\to$ Choose Pathway B (`G6`).** *(Recommended Tie-Breaker between B and C because both `G6` arXiv blockers are already cleared, whereas `G7` still awaits `O1` `L-TTA` full-PDF audit.)*
   - **Image-Processing Corruptions / Online Streaming $\to$ Clear `O1` (`L-TTA`) first, then Choose Pathway C (`G7`).** *(Fallback if `G7` kill-gate triggers on source-TS + `CLIPTTA`: pivot immediately to Pathway B `G6` using the same `CLIP`/`SigLIP` + `CIFAR-100-C` infrastructure.)*
3. **Q3 (Only if Q1 = NO, Q2 = NO, and the advisor explicitly mandates continuing the Dec 26 `X1 × X2` k-NN compression study):**
   - **Choose Pathway D (`XG03` $\to$ `XG02` $\to$ `XG01`)**, completing `O2` (`Certified Stopping`), recovering `runs.csv`, grounding byte cap $B$, and promoting verified `E01`–`E25` rows into `notes/evidence.csv` before locking `D5`.

---

## 5. Inaccessible Prior-Art Registry (`PLAN.md` §2 D1.2(4))

| ID | Work & Venue | Access Boundary | Required Action Before Claiming Novelty |
|---|---|---|---|
| **O1** | Wang et al., *Long-tailed Test-Time Adaptation for Vision-Language Models* (`L-TTA`, ICLR 2026, OpenReview) | Browser / anti-bot gate on OpenReview (not bypassed); only public summary checked (SyPs, RSs, BEM). | Human download & full-PDF audit required before advancing **G7** (`Pathway C`) past D4.5. |
| **O2** | *Certified Stopping for Active Model Selection* (ICLR 2027 submission, `openreview.net/forum?id=n7HVyAoPNh`) | Browser / anti-bot gate on OpenReview (not bypassed); only public summary checked (completion certificates, `FrontierCut`, `CertSELECT`). | Human download & full-PDF audit required before advancing **XG01** (`Pathway D`) past D4.5. |

---

## 6. Independent Adversarial Audit Record (EGM Goldfish Review — 27 December 2026)

Three fresh-context Goldfish subagents independently audited the initial draft of this synthesis against `notes/evidence.csv`, `logs/source-search-history.md`, `.tmb/PLAN.md`, and `tasks/task2612/` without conversation history. **All P0, Major, and Comprehension Blockers were resolved above:**

| Reviewer Role | Core Defects Identified | Exact Resolution Applied |
|---|---|---|
| **Hostile Design Critic (`egm-design`)** | (1) Scope conflation & pre-D5 GPU timing contradiction across Tiers 1–3; (2) `G6` binary `Waterbirds` set-size degeneracy, omitted `PCC`/`CALCoDe`/`SCRC` baselines, calibration leakage, & 100%-hard-class abstention loophole; (3) `G7` leaky target-TS kill-test, `ORDER11` meta-leakage, & missing clean fine-grained `SigLIP` regime; (4) `G1` `CIFAR-10` saturation, omitted continuous worst-class loss/LOO-CV/retraining comparators, & unstandardized head norms; (5) `XG01`/`XG03` uncounted encoder bytes & ill-posed stop rule (a). | Enforced strict 3-tier governance & one uniform pre-D5 gate; downgraded `G7`/`XG01` to Deferred pending `O1`/`O2`; added `PLAN.md` §5 4-column table; fixed all 4 Pilot-0 protocols, baselines, non-leaky splits, and `AND`/3-way kill-gates. |
| **Evidence Traceability Auditor (`egm-codebase-details`)** | Confirmed **63/63** `notes/evidence.csv` rows and all `D3.1`–`D3.4` / `S27` numbers exact; flagged: `E01`–`E25` (25 CSV rows) vs `N01`–`N03` (3 rows in `tasks/task2612_3/research-gap.md`), stale `gap-synthesis.md` §7 index, `G6` `AND` vs `OR` stop-criterion drift, `P32-C1` rounding (`+5.46..+46.88 pp`), and unlogged `TTABC`/`CLIPTTA` repo URLs. | Corrected local counts (`25 + 3`) and exact path `tasks/task2612_3/research-gap.md`; harmonized `gap-synthesis.md` §7 & §6.3; restored exact `P32-C1` figures and `TPT` scoping; logged `O1`/`O2` and official URLs in search history. |
| **Naive Reader Clarity Auditor (`egm-comprehension`)** | Undefined Pathway D math ($f_0, f, D(f), \Delta S = \Delta A - \Delta M$, $>2r$, denominator counterexample); unexpanded acronyms (`ECE`, `WGA`, `TTA`, `CP`, `VLM`, `SSL`); overloaded symbols (`A–D`, `R`, `m`, `k`); non-mutually-exclusive decision tree; oversized portrait tables for EN/VI LaTeX. | Added §0 Project Framing, Notation & Acronym Glossary, disambiguated symbols ($m_{\text{val}}$/$m_{\text{cal}}$, $N_{\text{resamp}}$, `Branch 1–4`, `dim-M`), inline Pathway D math definitions, compact tables, and a strict mutually exclusive decision tree with tie-breaker and fallback order. |

*(Note: EGM Goldfish review strengthens methodological rigor and catches blind spots, but does **not** substitute for human second-reader sign-off by `tducn`, `Tony`, or `Ân` under `.tmb/DELEGATES.md`.)*
