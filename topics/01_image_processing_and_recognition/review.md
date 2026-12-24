# How did computers learn to recognize images?

**D1–D2 synthesis · 24 December 2026.** [Review protocol](../../notes/review-protocol.md) · [Evidence table](../../notes/evidence.csv) · [Preliminary gap review](../03_model_selection_and_research_gaps/gaps.md)

Consider a handwritten 7 that is slightly tilted. The system must sample it without losing the slanted stroke, preserve the relation between strokes as the digit moves, and learn what evidence supports 7 rather than 1. These are separate problems. The history of image classification therefore follows both computation and data creation.

## 1. From a physical image to numbers

SEAC scanned an image on a rotating drum. A sensor measured reflected light, a threshold converted the measurement to a bit, and the computer stored a grid. With a 0.25 mm spacing over a 44 mm side, a binary image was 176 × 176 pixels: 704 44-bit words. This explains a concrete design choice. To count connected regions, the group compressed the image horizontally to save memory, so region area became approximate.

The programs counted dark pixels, traced regions, recentered shapes, and used a 3 × 3 window to extract boundaries. Local image operations existed before networks learned filter weights. In Figure 5, a radiating shape and a closed loop both produce an area measure of 142. If a classifier receives only that scalar, it cannot recover the difference. Information may have been lost during acquisition, compression, or aggregation; the paper does not isolate those causes. See [P01 and its figure checks](origins.md).

## 2. Labels entered at the teaching stage

In the 1959 system, a person taught the machine labelled characters. A sensor pair had four states: 00, 01, 10, and 11. The machine recorded which states had occurred for each class. For a new image it looked up the state at each pair and added scores for classes that had seen that state. A new character could share evidence with an earlier sample without matching every pixel.

Grouping pixels changed results differently depending on how training alphabets were combined. Moving from individual points to pairs reduced accuracy by 2.11 percentage points when five alphabets were learned separately, but increased it by 21.21 points when they were learned jointly. Both encodings could use the same theoretical table size. Storage alone cannot explain the reversal. See [P02](origins.md).

**A different choice is to retain examples.** With 1-nearest neighbour, a new image takes the label of the nearest stored example under a chosen distance. The challenge is what “nearest” means: shifting one stroke can change many pixels while preserving the class. Cover and Hart's theoretical result follows under their assumptions as sample size grows. It does not guarantee that the nearest pixels give the right answer on a finite image set. See [P05](../02_datasets_and_evaluation/datasets.md).

## 3. Why learn layered filters?

There are two ways to handle a shifted digit: align it first, or detect the same stroke at several positions and combine responses. The second reduces the need for one exact alignment rule, but pooling too much can erase the relative positions needed to distinguish shapes.

| Source | Learning mechanism | What the evidence supports |
|---|---|---|
| [Fukushima 1979–80](digits.md) | S cells detect patterns; C cells combine nearby responses. Layers self-organize through repeated presentations. | Selected figures show responses to shifts. Figures overlap across the two papers, and no test denominator supports a population accuracy claim. |
| LeCun et al. 1989 | Positions share local weights; label error updates the filters. | 64,660 connections but 9,760 free parameters. There were 102 errors among 2,007 segmented digits. Rejection rate must accompany error on accepted inputs. |
| LeCun et al. 1998 | LeNet-5 and several methods are compared on MNIST. | For k-NN, deskewing and framing reduced reported error from 5% to 2.4%. Preprocessing is part of the system comparison. |

Read [P04b, P04, P03](digits.md) for the 1979 milestone, layers, parameter counts, errors, and threshold selection. Read [P08](../02_datasets_and_evaluation/datasets.md) for differences between USPS and MNIST. Do not subtract the 1989 error from the 1998 error as an architectural benefit: data, pipeline, and evaluation changed.

## 4. From digits to natural images

A person may be holding a phone. Which label is the target? A system can improve aggregate error by recognizing faces more often while confusing more phone images.

In P06, researchers detected local points, formed a visual vocabulary, counted its patterns in each image, and trained classifiers. With the same vocabulary size, changing Naive Bayes to linear SVM reduced reported overall error from 28% to 15%. Phone recall fell from 70% to 55%, while phone-to-face confusion rose from 4% to 34%. This shows how selecting by overall error can conflict with protecting one class.

P07 organized web images by WordNet concepts and used human verification for object presence. A fine-grained dog label also indicates a dog. Evaluation must specify whether it scores the breed, parent category, or presence. The size of the full resource is not the size of every experiment. See [P06–P08](../02_datasets_and_evaluation/datasets.md).

## 5. What to carry into the next stage

- Labelled learning predates CNNs. CNNs made it possible to learn shared local filters across layers from task labels and prediction error.
- Keep separate the information stored, the labelling rule, and the metric used to choose a system. Improvement at one stage does not prove improvement at another.
- A key issue to check is the difference between the **selection score** and the **outcome to protect**. In the [VIBES analysis](../03_model_selection_and_research_gaps/gaps.md), 39 models tied for the top score in one group while their test accuracies spanned 4.62 points. This is evidence of ties under overall accuracy. The weakest-class question still requires per-image predictions.

This history ends at large-scale image resources. Later work is used to search for prior art, not to claim comprehensive coverage of CNNs, Transformers, or pretrained models. Those comparisons belong to D3.
