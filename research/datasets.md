# D2.3–D2.4 · What does a model compare, and what do we measure?

A tilted digit may be far from a same-class example under pixel distance. A phone may be close to a face image if they share incidental cues. To explain an error, trace the **information retained in the representation**, the **decision rule**, and the **label convention**.

Full texts P05–P08 were read, including the cited appendices, and the tables and figures used below were checked visually. Recalculations use published values. No experiment was rerun and image files were not individually audited. Years are publication years; experiment dates were not separately established.

## D2.4 · One row per evaluation protocol

| Source | Images and labels | Training/test split and duplication risk | Interpretable measure |
|---|---|---|---|
| [P03 · LeCun et al., 1989, §2.1](https://henriquetmaia.github.io/pdf/papers/lecun1989.pdf#page=2) | USPS envelope digits, 10 classes; contractor segmented characters. Image segmentation and label confirmation are distinct roles. | 7,291 / 2,007 characters. Writer/envelope separation is unverified. | Error on segmented digits. With rejection, report rejection rate too. |
| [P08 · MNIST, 1998, §III.A](https://princetonuniversity.github.io/NEU-PSY-502/_static/pdf/Class%204/LeCunn1998.pdf#page=10) | NIST SD-3 from Census Bureau employees and SD-1 from high-school students; inherited labels 0–9. Per-image label audit is not described. | 60,000 train, 10,000 test; 5,000 test images from each source. SD-1 is split by writer, SD-3 by data blocks. | Digit error rate. Figure 10 separately studies rejection. |
| [P06 · Csurka et al., 2004, §3.1](https://www.cse.psu.edu/~rtc12/CSE586/papers/bowCsurka-eccv-04.pdf#page=8) | XRCE and University of Graz images; face images also collected from the Web. Seven classes, one target label even when several objects appear. Adjudication of ambiguous labels is unclear. | 1,776 images, 10-fold cross-validation. Per-fold counts and separation by identity/object/scene are not given. | Top-scoring class; overall image error, class recognition rate, and average rank of the correct class. |
| [P07 · ImageNet, 2009, §§1–3](https://vision.stanford.edu/documents/ImageNet_CVPR2009.pdf) | Web images retrieved using WordNet senses; Amazon Mechanical Turk workers verify object presence. Reported resource: 3.2M images in 5,247 synsets across 12 subtrees. | This is resource scale as reported in 2009. Each experiment selects its own subset and split. | Label validity in the resource is distinct from model predictive ability. |
| [P07-C1 · §4.1, Figure 8](https://vision.stanford.edu/documents/ImageNet_CVPR2009.pdf#page=5) | Animal branch; Caltech256 images from 16 overlapping classes are test positives, with 15 other classes as negatives for each class. | About 20 duplicates per class were removed from test per footnote 7; final total is not given here. | ROC detects positives versus false alarms under thresholds, averaged over 16 classes. |
| [P07-C2 · §4.2, Figure 9](https://vision.stanford.edu/documents/ImageNet_CVPR2009.pdf#page=6) | Animal branch; binary presence of each concept. | Randomly split positive images 90/10 within each synset. Ten images per synset form the negative sample pool. Object-level independence is unverified. | AUC, area under ROC, averaged by node depth in the hierarchy. |

**Comparison limit.** Do not subtract digit error from animal ROC AUC. Even two error percentages from P03 and P08 change writer population, segmentation, image size, and training-set size at once. Start with comparisons within one experiment when isolating a mechanism.

## P05 · When does numerical proximity help predict a label?

Cover and Hart, [“Nearest Neighbor Pattern Classification”](https://isl.stanford.edu/people/cover/papers/transIT/0021cove.pdf), *IEEE Transactions on Information Theory*, 1967, pp. 21–27. Retain as mathematical context. In §VII, a constructed two-class example has Bayes error 1/4 and asymptotic 1-nearest-neighbour error 1/3. This is a limiting theoretical result under stated assumptions, not a finite image benchmark.

## P06 · Local descriptors and bag of keypoints

Csurka et al., [“Visual Categorization with Bags of Keypoints”](https://www.cse.psu.edu/~rtc12/CSE586/papers/bowCsurka-eccv-04.pdf), ECCV workshop, 2004, 16 pages. Read the full text.

The pipeline detects local points, computes descriptors, quantizes them into a visual vocabulary, counts keypoints, and classifies the resulting vector. The paper compares 1,000-word vocabulary classifiers on a seven-class, 1,776-image set under 10-fold cross-validation. Printed overall error falls from 28% for Naive Bayes to 15% for linear SVM. Phone recognition falls from 70% to 55%; phone-to-face confusion rises from 4% to 34%. Percentages are rounded, fold counts are unavailable, and this is not evidence about all natural-image tasks. It is a useful counterexample to relying on aggregate error alone.

## P07 · ImageNet resource and hierarchy-aware evaluation

Deng et al., [“ImageNet: A Large-Scale Hierarchical Image Database”](https://vision.stanford.edu/documents/ImageNet_CVPR2009.pdf), CVPR 2009, 8 pages. The database organizes web images by WordNet concepts and uses human verification for object presence. The paper's retrieval filtering and hierarchical concept experiments use different protocols. In §4.1, filtering changes the retrieval database before ROC comparison. In §4.2, descendant evidence supports parent concepts and is scored by AUC. Neither should be relabelled generic multiclass accuracy.

## Search log

24 December 2026. Full texts were opened through the links above; P05–P08 comprise 7 + 16 + 8 + 47 pages. The table and figure checks use printed pagination. Search-result counts were not preserved for every discovery query, so they remain unknown. Counts of search rows do not establish coverage.

| ID | Search route | Result |
|---|---|---|
| SC1 | Cover–Hart title and journal metadata | P05 full text and theory example checked |
| SC2 | Bag-of-keypoints title / ECCV workshop source | P06 full text, tables, and confusion values checked |
| SC3 | ImageNet database title / CVPR source | P07 full text and separate protocols checked |
| SC4 | LeCun 1998 / MNIST source | P08 full text, split description, and results checked |

The review is selective. It does not claim that every dataset, descriptor, or benchmark from this period has been covered.
