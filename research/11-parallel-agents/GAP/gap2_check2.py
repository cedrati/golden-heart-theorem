"""GAP2 controle, toutes classes : multiensembles (n, |d2|) avec |d2| < 480000, n <= 10^9, contre S2."""
import json
from collections import Counter
F = {'twins': '1-9-11-2-2_100000000000', 'mirror': '1-2-2-11-9_100000000000', 'witness': '1-1-1-2-1-2-1-2-6_1000000000',
     'c1835': '1-4-8-3-5_1000000000', 'cousin': '2-2-5-5-5_1000000000'}
for c, f in F.items():
    J = json.load(open('gap2_%s_1000000000.json' % c))
    mine = Counter((abs(n), abs(d)) for z, Y, n, d in J['pts'] if abs(d) < 480000)
    mines = Counter((abs(n), d*(1 if n > 0 else -1)) for z, Y, n, d in J['pts'] if abs(d) < 480000)
    s2 = Counter(); s2s = Counter()
    for l in open('../S2/small_%s.txt' % f):
        n, Y, d = map(int, l.split())
        if n <= 10**9: s2[(n, abs(d))] += 1; s2s[(n, d)] += 1
    print('%-8s GAP2 %6d  S2 %6d  |d2| identiques %s  signe identique %s  ; GAP2 seulement : %d, S2 seulement : %d'
          % (c, sum(mine.values()), sum(s2.values()), mine == s2, mines == s2s, sum((mine - s2).values()), sum((s2 - mine).values())))
