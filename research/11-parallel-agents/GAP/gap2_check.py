"""GAP2 controle : comparaison avec S2 (couples (n, d2) avec |d2| < 480000) ; convention s = d2*signe(n)."""
import json, sys
from collections import Counter
J = json.load(open(sys.argv[1])); N = J['N']
mine = Counter((abs(n), d*(1 if n > 0 else -1)) for z, Y, n, d in J['pts'] if abs(d) < 480000)
s2 = Counter()
for l in open('../S2/small_1-9-11-2-2_100000000000.txt'):
    n, Y, d = map(int, l.split())
    if n <= N: s2[(n, d)] += 1
print('GAP2 : %d, S2 : %d, identiques : %s' % (sum(mine.values()), sum(s2.values()), mine == s2))
if mine != s2: print('diff', list((mine - s2).items())[:5], list((s2 - mine).items())[:5])
