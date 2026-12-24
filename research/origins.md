# From optical signals to character labels

**D1.3, D2.1–D2.3 · 24 December 2026.** Both complete scans were read, including figures, tables, and discussion. IDs P01 and P02 follow the [plan](../PLAN.md). Recalculations and interpretation are separated from values printed by the authors.

**When did a machine begin to classify?** Look for where class names enter. In P01, a bit means only that a sampled location was dark enough. In P02, a one in the column for I means that the machine has seen that sensor-state combination in a training example labelled I. At prediction time, it accumulates evidence for each class and chooses the largest score. P02 is supervised learning. These are two illustrative milestones, not sufficient evidence for a “first” claim.

| Question | P01 · Kirsch et al. | P02 · Bledsoe and Browning |
|---|---|---|
| Input | Physical image on a rotating drum, adjustable brightness threshold | Character projected onto a 10 × 15 sensor grid |
| Human choices | Scan spacing, threshold, and goal-specific operations | Sensor grouping, alphabet set, labelled examples, and scoring rule |
| Stored by computer | Binary image array | States observed for each sensor group while teaching each class |
| Output | Transformed image or measurement such as area and region count | Class scores and winning label; one variant also uses a dictionary |
| Comparison limit | No labelled train/test classification experiment | Recognition rates by configuration, but no writer-held-out record |

## P01 · How did an image become data?

R. A. Kirsch, L. Cahn, C. Ray, and G. H. Urban, “Experiments in Processing Pictorial Information with a Digital Computer,” pp. 221–229, [DOI](https://doi.org/10.1145/1457720.1457763), [nine-page NIST full text](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=821692).

### Dates and source identity

| Date | Evidence | Use |
|---|---|---|
| November 1956 | [p. 222, §II.C](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=821692#page=2) | First connection of the scanner to SEAC according to the authors |
| December 1957 | [Printed front matter](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=821692#page=1), [Crossref event field](https://api.crossref.org/works/10.1145/1457720.1457763) | Eastern Joint Computer Conference, Washington, D.C. |
| 1958 | [Crossref publication field](https://api.crossref.org/works/10.1145/1457720.1457763) | DOI metadata publication year |
| 1 January 1960 | [NIST record](https://www.nist.gov/publications/experiments-processing-pictorial-information-digital-computer) | NIST record year; it lists Kirsch alone and a title containing “with Processing.” Cite the four authors and printed title for the paper. |

It is safe to write that Kirsch et al. described the system at a 1957 conference. These three records do not explain why publication fields differ. Count one work.

### From paper image to computation

In [§I–II, Figures 1–3](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=821692#page=2), the aim is to reduce the work of people viewing an image and manually describing it for computer entry. The group added a scanner and display to the general-purpose SEAC computer.

1. Mount the image on a drum. As it rotates, a receiver moves along the axis. Each step measures reflected light from a square 0.25 mm cell.
2. Compare the signal with a manually set threshold. A sufficiently dark cell becomes bit 1; a sufficiently bright cell becomes bit 0. Sampling location and retained brightness levels are separate design decisions.
3. SEAC stores bits. For display, the program maps bit-1 positions to dots. Figure 3 varies the threshold during one scan to suggest grey levels; another option is repeated scans at different thresholds.

**Arithmetic check (pp. 222–223):** 44 / 0.25 = 176 cells per side. Thus 176² = 30,976 bits = 704 words of 44 data bits. Packed continuously into 8-bit bytes, this is 3,872 bytes. Against the described 1,500-word memory, the image alone uses about 46.9%. This excludes the program and intermediate state. A full scan took about 25 seconds. The discussion on [p. 229](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=821692#page=9) gives about 30 seconds for total area and one to three minutes or longer for region counting, depending on the image. These are different operations on SEAC.

### Algorithms that actually ran

| Operation | Mechanism and evidence | Interpretation limit |
|---|---|---|
| Count dark area and regions | [pp. 224–225, Figures 4–5](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=821692#page=4). Count dark bits for area; to separate regions, find a dark point, trace its region, count and erase visited points, then search for the next region. | Memory limits led the region routine to compress horizontally by a factor of four. Figure 5 area is approximate and uncorrected; a full-resolution counter was only planned. |
| Centering | [p. 225, Figure 6](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=821692#page=5). Compute the centroid and translate the L-shaped pattern. | A programmed rule reduces position differences. |
| Boundary extraction | [Figures 7–8](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=821692#page=5). Inspect a 3 × 3 window; erase a centre point if all nine are black. Black points next to white remain as a boundary. | Repeated extraction and inversion can grow specks until they connect to the character. More iterations are not automatically better. |
| Noise example | [p. 226, Figures 9–10](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=821692#page=6). Add noise to P and repeat a transform 50 times. | Authors still recognized the shape visually. This is not measured accuracy over a set of images. |

**Counterexample from Figure 5.** Object 3 has radiating lines; object 8 is a closed loop. Both produce area 142 after compression. If the label must distinguish them and a classifier receives only area, a fixed decision function must return the same result for both. Information may be lost during acquisition/compression or when reducing the image to one number; the table does not isolate the loss at each step.

**Evidence boundary.** [§III–VI, pp. 226–229](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=821692#page=6) distinguish analysis, transformation, and simulation. In an aerial-image task, two region-finding and alignment steps were complete while terrain output remained unfinished. Key-point character recognition was proposed, not reported on an independently labelled test set. Do not use P01 to rank classifiers.

## P02 · Labelled learning before CNN backpropagation

W. W. Bledsoe and I. Browning, “Pattern Recognition and Reading by Machine,” Eastern Joint Computer Conference, 1959, pp. 225–232, [DOI](https://doi.org/10.1145/1460299.1460326), [Crossref](https://api.crossref.org/works/10.1145%2F1460299.1460326), [eight-page full-text scan](https://haralick.org/ML/pattern_recognition_and_reading_by_machine.pdf).

### Teach an I, then read a new character

According to [pp. 225–227, Figures 1–4](https://haralick.org/ML/pattern_recognition_and_reading_by_machine.pdf#page=2), the 150 binary positions are randomly divided into 75 disjoint pairs. Each pair has four states, 00, 01, 10, and 11. Each pair-state points to a 36-bit memory word; each bit represents a class in the designer's character table.

1. **Teach:** in Figure 1b, pair one sees two dark points and reads 11; pair two sees two light points and reads 00. Given label I, the program sets bit 19 in the two selected words and repeats for the remaining 73 pairs.
2. **Teach another sample:** when I shifts, pair one may read 00. Add 00 for I while retaining the mark for 11. In the basic version, seeing an already recorded state does not increase its weight.
3. **Recognize:** a new image selects 75 memory words. For each class, sum its bits across those words. Scores range from 0 to 75. Choose the largest; the original rule permits an arbitrary choice on a tie. A score of 60/75 is not an 80% probability of correctness.

An unseen image can receive support from states observed across different same-class examples. This also explains saturation: if every pair has seen all four states for every class, every image scores 75 for every class.

### The comparison worth preserving

On [p. 228, Figures 6–7 and following text](https://haralick.org/ML/pattern_recognition_and_reading_by_machine.pdf#page=4), the authors change group size from one point to two on separated, printed handwritten characters. An “alphabet” is a set of character examples.

| How five alphabets are trained | Single points, n=1 | Pairs, n=2 | n=2 minus n=1 |
|---|---:|---:|---:|
| Train separately; report average | 56.12% | 54.01% | −2.11 percentage points |
| Train all five jointly | 46.42% | 67.63% | +21.21 percentage points |

**Memory check:** using the formula on [pp. 228–229](https://haralick.org/ML/pattern_recognition_and_reading_by_machine.pdf#page=5), disjoint groups on 150 binary sensors and 36 classes require `2^n × (150/n) × 36` table bits. This is 10,800 bits for n=1 and n=2. It is theoretical table capacity, excluding scoring description, program, temporary RAM, and time.

The change from points to pairs changes the spatial relation the table can retain. With shifted samples, each individual point may already have been seen as both dark and light while a pair can still have unseen combinations. The direction of the measured change depends on how training samples are grouped. The paper does not prove that saturation explains the full difference. Writer count, writer-level split, per-image results, and uncertainty are not sufficiently reported to establish performance on unseen writers.

### Details hidden by an abstract

- [pp. 229–230, Tables I–II](https://haralick.org/ML/pattern_recognition_and_reading_by_machine.pdf#page=6) test several position-handling methods, including shifting an image through positions and taking the highest score. This increases computation. For connected handwriting, choosing each character's origin also depends on segmentation.
- [pp. 230–231, Figures 9–10](https://haralick.org/ML/pattern_recognition_and_reading_by_machine.pdf#page=7) include a variant that compares a normalized score vector to a class-typical distribution using total absolute deviation. Figure 10 tests five random groupings on the same sample set. This is variation due to grouping, not five independent writer sets.
- [p. 232, Figures 11–12](https://haralick.org/ML/pattern_recognition_and_reading_by_machine.pdf#page=8) use a dictionary to select the highest-scoring character sequence. “the” scores 49 + 47 + 50 = 146, two above “tie.” The dictionary has 677 short words. The 94.32% at the bottom of Table II uses context and position correction and is excluded from isolated-character comparisons.

## Candidate question from these sources

When comparing representations, does the result change if the same number of training images is spread over more writers? Hold per-class image count, table capacity, and a writer-disjoint test set constant. Vary the number of writers supplying training samples; record accuracy, ties, and class saturation. Without writer IDs this cannot be checked. This is a methodological hypothesis, not a novelty claim; inspect writer-disjoint recognition and lookup-based models first.

## Search log

24 December 2026. The two papers were selected under D1.3, with no year limit. All 9/9 and 8/8 pages were read from rendered PDF pages. Figure 5 of P01 and Figure 1 of P02 were enlarged to check cells. Web search identified sources; result counts were not treated as statistical samples.

| Search | Route | Kept result |
|---|---|---|
| OR1 | Opened the two PDFs and NIST record linked in the plan | Two papers; NIST is metadata cross-check |
| OR2 | `"Experiments" "pictorial information" Kirsch 1957 DOI ACM` | P01, DOI checked against Crossref and printed title |
| OR3 | `"Pattern recognition and reading by machine" Bledsoe Browning DOI 1959 ACM` | P02, DOI checked against Crossref, title, authors, and pages |

Index records are not separate papers. No experiment was rerun. Page numbers refer to printed pagination; PDF links point to those scanned pages.
