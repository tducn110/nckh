# From one stroke to a digit label

**D2.3 · Full-text notes on P04b, P04, and P03.** All 24 pages of these three texts were read, including figures, captions, and references. Page numbers below refer to printed pagination. Reviewed 24 December 2026.

A slanted stroke can occur at several positions. Fixing a detector to one position can miss it after a shift; discarding all position information can make the shape's structure ambiguous. Fukushima and LeCun both place detectors at multiple positions. They differ in how detectors are taught and how the final prediction is checked.

## P04b · Fukushima, IJCAI 1979, pp. 291–293

[Conference record](https://ijcai.org/proceedings/1979/66) · [Official full text](https://ijcai.org/proceedings/1979/0066.pdf) · “Self-Organization of a Neural Network which Gives Position-Invariant Response.”

- Page 291 frames the problem: the same shape at different positions can produce different responses in a Cognitron. The paper already uses the name Neocognitron and describes paired S and C layers.
- Page 292, §§2–3 describes cells detecting the same feature at different positions. When one representative cell is selected, the learned change applies to its group. Evidence at one location can therefore affect processing of the same stroke elsewhere.
- [Page 293, §4 and Figure 1](https://ijcai.org/proceedings/1979/0066.pdf#page=3) presents five base patterns, 0–4, repeated at random positions and several recognized variants. The figure illustrates responses to selected variants. It gives no denominator for all test cases, so counting correct cells in the figure as accuracy invents a measurement.

**How to cite the 1979 milestone.** The three-page conference paper directly supports it. [Pages 193 and 201 of P04](https://www.cs.princeton.edu/courses/archive/spring08/cos598B/Readings/Fukushima1980.pdf#page=9) also cite a Japanese report P04a, record MBE 78-109. Only its citation has been verified. The [October 1979 Japanese journal paper](https://search.ieice.org/bin/summary.php?id=j62-a_10_658) has a [separate library record](https://ndlsearch.ndl.go.jp/en/books/R000000004-I2066671); full text requires login. Do not use that journal record as a substitute for the technical report. Do not confuse the journal publication date with P04's manuscript receipt date, 28 October 1979.

## P04 · Fukushima, Biological Cybernetics 36, 1980, pp. 193–202

[DOI](https://doi.org/10.1007/BF00344251) · [Full text at Princeton](https://www.cs.princeton.edu/courses/archive/spring08/cos598B/Readings/Fukushima1980.pdf) · “Neocognitron.”

### Following an A through the network

1. **Detection.** Figures 2–3, p. 195, show that each S cell sees a local region. A group of S cells shares a connection pattern for a feature such as the pointed top of A. A shift can move the response to a neighbouring cell. A response moving with a stroke is not the same as proving the final output is invariant.
2. **Pooling positions.** Page 196, equations 4–6, combines nearby S signals in C cells using fixed weights, inhibition, and saturation. C can still respond when the strongest S cell changes. Calling C a pure max operation omits this mechanism.
3. **Learning.** Pages 197–198, equations 7–8 and Figure 4, describe competition that selects at most one representative per S plane, then strengthens the plane's connections according to that representative. The network is not given a class label as a target. The selectivity parameter on p. 196 trades discrimination between similar shapes against tolerance to distorted strokes.
4. **Combining structure.** [Figures 5, pp. 198–199](https://www.cs.princeton.edu/courses/archive/spring08/cos598B/Readings/Fukushima1980.pdf#page=6) illustrate combining strokes by spatial relations. This is a mechanism illustration; Figures 6–7 show digit simulations.

### Evidence and limits

[§5, pp. 199–201](https://www.cs.princeton.edu/courses/archive/spring08/cos598B/Readings/Fukushima1980.pdf#page=7) describes 16 × 16 inputs, three S/C pairs, and 24 final C cells. Five base patterns are each presented 20 times: **100 presentations** with position shifts. This does not give writer count, independent sample count, or test-image count. Figure 6 repeats P04b's Figure 1 examples and adds final responses; Figure 7 traces digit 4 across layers. These papers from one group are not independent replications.

Page 201 also reports trials on X, Y, T, Z and an experiment with ten digits. The latter is sensitive to configuration and presentation. The authors hypothesize that more planes would help but could not run the larger configuration because of memory limits. It is not a measured improvement. To use the network for labelled classification, a separate mapping from cells to labels would need to be defined and evaluated on examples not used to set it.

## P03 · LeCun et al., Neural Computation 1(4), 1989, pp. 541–551

[DOI](https://doi.org/10.1162/neco.1989.1.4.541) · [Full-text scan](https://henriquetmaia.github.io/pdf/papers/lecun1989.pdf) · “Backpropagation Applied to Handwritten Zip Code Recognition.”

### Prediction unit and split

[§§2–3.1 and Figure 1, pp. 542–543](https://henriquetmaia.github.io/pdf/papers/lecun1989.pdf#page=2) show postal digits on envelopes processed in Buffalo, NY. A postal contractor located and segmented the digits before the network. After removing extra marks, each image was scaled into a 16 × 16 frame and grey values normalized to [−1, 1]. Ten outputs represent ten classes.

**Count check:** 7,291 training + 2,007 test = 9,298 digits. The authors warn that both sets contain ambiguous examples or possibly incorrect labels. The paper does not establish that writers are fully disjoint or document per-image label audits. This is P03 postal data, not MNIST.

### What was learned and what was designed?

[§§3.2–4, pp. 544–547](https://henriquetmaia.github.io/pdf/papers/lecun1989.pdf#page=4). Designers chose local receptive fields, two-pixel shifts, layer connectivity, and shared weights across positions in a map. Backpropagation updated coefficients from squared label error, using a diagonal Hessian approximation and per-example updates. When one coefficient is reused across positions, those positions jointly contribute to its update.

| Layer | Connections including bias | Free parameters |
|---|---:|---:|
| H1, 12 maps of 8 × 8 | 768 × (25 + 1) = 19,968 | 12 × 25 + 768 = 1,068 |
| H2, 12 maps of 4 × 4 | 192 × (8 × 25 + 1) = 38,592 | 12 × 200 + 192 = 2,592 |
| H3, 30 units | 30 × (192 + 1) = 5,790 | 5,790 |
| Output, 10 units | 10 × (30 + 1) = 310 | 310 |
| Recalculated total | 64,660 | 9,760 |

This checks the count on p. 546. Biases at each H1/H2 position are counted separately; assuming one bias per filter gives the wrong total. Relative to an independent parameter for every connection in this diagram, free parameters are 84.91% fewer. This is not a measured runtime reduction. The paper does not specify exactly how eight H1 maps were selected for each H2 map, which limits exact reproduction.

**Figure note:** in the linked scan, [p. 545](https://henriquetmaia.github.io/pdf/papers/lecun1989.pdf#page=5) places the error curve under the architecture caption, and [p. 548](https://henriquetmaia.github.io/pdf/papers/lecun1989.pdf#page=8) places the layer diagram under the error caption. Cite page and content with §3.3 or §5 to avoid swapping them.

### Rechecking results and denominators

[§§5–5.1, pp. 547–548](https://henriquetmaia.github.io/pdf/papers/lecun1989.pdf#page=7). Twenty-three passes imply 23 × 7,291 = 167,693 training presentations. Keep printed values separate from recalculation.

| ID | Result | Interpretation limit |
|---|---|---|
| P03-C1 | Training errors 10/7,291 ≈ 0.137%; test errors 102/2,007 ≈ 5.082%. Printed values are 0.14% and 5.0%. | 5.082% rounds to 5.1% at one decimal. Retain both values; the report does not resolve the discrepancy. |
| P03-C2 | A fully connected network with 40 hidden units reports 8.1% test error. Difference from the shared-weight network is about 3.1 points using printed values. | Depth, connectivity, and parameterization all change. The difference cannot be attributed only to weight sharing. |
| P03-C3 | To keep error near 1% on accepted cases, the local network rejects 12.1%; the fully connected model rejects 19.4%. | Automatic coverage is 87.9% and 80.6%, a 7.3-point difference. This is not 99% accuracy on all mail. |

**Why recheck the operating point?** The criterion is the difference between the two strongest outputs. The authors say they used the test results themselves to set the rejection threshold. Error near 1% must therefore be remeasured on new mail before deployment. They tracked test results after each pass, but tracking alone does not prove test-based epoch selection. The p. 549 caption reports 9% rejection for another network; do not merge it with P03-C3.

[§§5.2–6, pp. 549–550](https://henriquetmaia.github.io/pdf/papers/lecun1989.pdf#page=9) describe a camera and digital signal processor. On normalized inputs, the processor alone exceeded 30 digits/second; the acquisition pipeline achieved 10–12 digits/second. Different measurement boundaries explain why model-only throughput is not end-to-end throughput.

## From the history to a testable question

P03 p. 544 cites Fukushima when motivating preservation of relative position. This is a specific textual connection. A shared 16 × 16 input does not make the experiments equivalent: P04 illustrates response stability to distortions in simulated patterns, while P03 assigns explicit classes to real digit crops, with possible segmentation errors before the network.

**Question for further review:** If a rejection threshold is fixed on clean calibration data, how do error among automatically accepted images and manual-review rate change when the crop shifts, a stroke is missing, or a neighbouring stroke joins it? Separate shifts that preserve the digit from crops that remove information. Keep variants of one source digit together, split by writer/source before generating variants, and measure both outcomes per class. Mark ambiguous transformations separately rather than assuming the old label remains valid.

This is a **search direction**, not a novelty claim. Search selective prediction, handwriting segmentation failures, and distribution shift. Lower its priority if a same-condition comparison exists or realistic crop errors cannot be generated.

## Additional source-search log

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
