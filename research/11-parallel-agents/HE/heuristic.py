"""Is the absence of level 0 for the twins surprising? A heuristic from S2's data (all pairs with |d2| < 480,000, n <= 10^11).
For |k| <= 400 (k = d2/240): how many values allowed by the mod-7 law (k = 0, 1, -1 mod 7) are reached at all,
how many in the class k = 0 mod 7 (the only class where 0 could be), and in which decade of n each level first appears.
Run: python3 heuristic.py   Output: heuristic.txt"""
import os, math
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
def load(f):
    R = []
    for l in open(os.path.join(HERE, '..', 'S2', f)):
        if l.startswith('#') or not l.strip(): continue
        p = l.split(); R.append((int(p[0]), int(p[1]), int(p[-1]) // 240))
    return R
for name, f in [('twins', 'small_1-9-11-2-2_100000000000.txt'), ('mirror', 'small_1-2-2-11-9_100000000000.txt')]:
    R = load(f); K = 400
    allowed = [k for k in range(-K, K + 1) if k % 7 in (0, 1, 6)]
    first = {}
    for n, Y, k in R:
        if abs(k) <= K and (k not in first or n < first[k]): first[k] = n
    print(name, ': pairs with |k| <= 2000:', len(R), '; allowed values with |k| <= 400:', len(allowed),
          '; reached:', len(first), '(%.0f %%)' % (100 * len(first) / len(allowed)))
    dec = defaultdict(int)
    for k, n in first.items(): dec[int(math.log10(n))] += 1
    print('   new levels (|k| <= 400) first reached, by decade of n (10^d):', dict(sorted(dec.items())))
    z = [k for k in allowed if k % 7 == 0 and k != 0]
    hit = sum(1 for k in z if k in first)
    print('   class k = 0 mod 7, k != 0, |k| <= 400:', len(z), 'values,', hit, 'reached (%.0f %%)' % (100 * hit / len(z)))
