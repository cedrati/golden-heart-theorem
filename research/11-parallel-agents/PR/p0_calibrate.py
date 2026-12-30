"""Step 0: recompute C1 on all 1309 classes of classes.tsv (m <= 34) with prlib, compare to B3/s6_candidate.txt."""
import sys; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from prlib import *
from collections import Counter
cnt = Counter(); hits = []
for line in open(os.path.join(RES, '10-first-seeds', 'classes.tsv')):
    if line.startswith('#') or line.startswith('a-b'): continue
    f = line.rstrip('\n').split('\t'); m = int(f[0]); w = tuple(int(x) for x in f[1].split()); st = f[2]
    c1, cyc, rest = C1(w); cnt[(st, c1)] += 1
    if c1: hits.append((m, w, st, sum(w) % 2, rest))
print('status, C1 ->', dict(cnt))
for h in hits: print('C1 true:', *h)
