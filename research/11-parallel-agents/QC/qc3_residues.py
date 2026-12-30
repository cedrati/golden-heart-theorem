"""QC3 : repartition de d2 mod 2^k, 3^k, 5^k, 7^k sur les points de X (|z| <= 3Y, Y < YMAX), par classe et par orbite t = zY mod 7.
Question : le zero (d2 = 0 mod p^k) est-il atteint pour les jumelles dans l'orbite t = +-2 ?  (exact, Fraction)"""
import sys
from collections import Counter, defaultdict
from qclib import *
YMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 80
MODS = [32, 64, 128, 9, 27, 25, 125, 49, 343]
pts = [(z, Y) for Y in range(1, YMAX) for z in range(-3*Y, 3*Y+1) if inX(z, Y)]
h = {p: Y2H(*p) for p in pts}
assert all(v.denominator == 1 for v in h.values())
print('%d points de X (Y < %d)' % (len(pts), YMAX))
for key in DATA:
    Q = DATA[key][2]
    vals = defaultdict(list)
    for (z, Y) in pts:
        d = int(h[(z, Y)] + ev(Q, (z, Y))); t = (z*Y) % 7
        vals[min(t, 7-t)].append(d)
    for t in sorted(vals):
        v = vals[t]; g = 0
        for d in v: g = gcd(g, d)
        nz = sum(1 for d in v if d == 0)
        line = []
        for M in MODS:
            c = Counter(d % M for d in v)
            line.append('%d:%s' % (M, 'oui' if c[0] else 'NON'))
        # niveaux d2/g mod 2, 4 (parite du quotient)
        cq = Counter((d//g) % 4 for d in v if g)
        print('%-6s t=+-%d : %4d pts, zeros %d, pgcd %d, (d2/pgcd mod 4) %s ; 0 atteint mod : %s'
              % (key, t, len(v), nz, g, dict(sorted(cq.items())), ' '.join(line)))
