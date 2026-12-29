"""26/12/2026. Arithmetic and finite counterexamples only. Run with python3 check.py."""
import csv
from collections import Counter
from itertools import product
from math import ceil, dist, log
from pathlib import Path

root = Path(__file__).resolve().parents[2]
with (root / 'topics/03_model_selection_and_research_gaps/vibes-ties.csv').open() as f:
    rows = list(csv.DictReader(f))
ties = [r for r in rows if int(r['n_top_tied']) > 1]
assert len({(r['dataset_shots'], r['classifier']) for r in rows}) == len(rows) == 24
assert all(abs(float(r['test_max_pct']) - float(r['test_min_pct']) -
               float(r['test_range_pp'])) < 0.00011 for r in rows)
assert len(ties) == 12
print('VIBES: ties / rows, max test range (pp)')
for classifier in sorted({r['classifier'] for r in rows}):
    subset = [r for r in rows if r['classifier'] == classifier]
    print(classifier, sum(r in ties for r in subset), '/', len(subset),
          max(float(r['test_range_pp']) for r in subset))

# XG01. One loss in 19 positives, plus a single unknown with identical predictions.
assert 1/20 <= .05 < 1/19
print('5 pp: implied residual queries in 2 pairs', round(15*58.6)-900)
# For one class, unread labels independently include or exclude each signed change.
cases = 0
for delta in product((-1, 0, 1), repeat=4):
    for threshold in (2, 5, 10):
        weights = [100*d - threshold for d in delta]
        values = [sum(x*w for x, w in zip(mask, weights))
                  for mask in product((0, 1), repeat=4)]
        assert min(values) == sum(min(0, w) for w in weights)
        assert max(values) == sum(max(0, w) for w in weights)
        cases += 1
print('XG01: extrema checked', cases)

# Fixed independent audit, zero lost correct predictions, Bonferroni over 10 classes.
review = Path(__file__).with_name('review.md').read_text()
for tau in (.02, .05, .10):
    sizes = []
    for models in (1, 4, 20):
        alpha = .05 / (10 * models)
        n = ceil(log(alpha) / log(1 - tau))
        assert (1 - tau)**n <= alpha < (1 - tau)**(n - 1)
        sizes.append(n)
    assert f"| {round(tau*100)} pp | {sizes[0]} | {sizes[1]} | {sizes[2]} |" in review
    print('XG01: zero-loss audit per class', tau, sizes)

# XG02. Neighbors are IDs. Labels are constant for each ID.
labels = 'AABBCAB'
def winner(ids):
    return Counter(labels[i] for i in ids).most_common(1)[0][0]
ref, flip, stable = {0,1,2}, {0,2,3}, {0,1,3}
assert len(ref & flip) == len(ref & stable) == 2
assert winner(ref) == winner(stable) != winner(flip)
print('XG02: 2/3 overlap, votes', *(winner(ids) for ids in (ref, flip, stable)))

# XG03. Centered, diagonal covariance. First PCA axis is x.
points = [(0,-2),(0,2),(3,0),(-3,0)]
assert sum(x*y for x,y in points) == sum(x for x,y in points) == sum(y for x,y in points) == 0
assert sum(x*x for x,y in points) > sum(y*y for x,y in points)
def farthest(bank):
    return max(range(1,len(bank)), key=lambda i: dist(bank[0], bank[i]))
projected = [(x,) for x,y in points]
assert (farthest(points), farthest(projected)) == (1,2)
print('XG03: second IDs', farthest(points), farthest(projected))

# XG04. Max net drop in recall and worst-class recall can rank in opposite order.
base, a, b = [100,60], [87,65], [99,59]
def drop(candidate):
    return max(x-y for x,y in zip(base,candidate))
assert min(a)>min(b) and drop(a)>drop(b)
print('XG04: (min recall, max drop)', [(min(x),drop(x)) for x in (a,b)])

# XG05. Li et al. Table 3, rounded GPU Wh. VGG16 vs APoZ.
n = ceil((154.27-138.59)/(8.93e-7-5.61e-7))
assert n == 47228916
print('XG05: illustrative inference count', n)
