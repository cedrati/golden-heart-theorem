"""QC6 : la partie 2-adique.  (a) Y^2 H mod 2^k est-il fonction de (z,Y) mod 2^k (k = 6..10) ? (test de collision, Y < YMAX)
(b) pour chaque classe et chaque k : le residu 0 de d2 mod 2^k est-il atteint sur les points testes, dans l'orbite t = +-2
(jumelles) / dans toutes les orbites (autres) ?  (c) parite de d2/1680 dans l'orbite candidate des jumelles."""
import sys
from collections import Counter
from qclib import *
YMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 260
pts = [(z, Y) for Y in range(1, YMAX) for z in range(-Y*3, 3*Y+1) if inX(z, Y)]
h = {p: int(Y2H(*p)) for p in pts}
print('%d points (Y < %d, |z| <= 3Y)' % (len(pts), YMAX))
for k in range(6, 11):
    M = 2**k; tab = {}; n = coll = 0
    for p in pts:
        key = (p[0] % M, p[1] % M); v = h[p] % M
        if key in tab:
            n += 1; coll += tab[key] != v
        else: tab[key] = v
    print('(a) M = 2^%d : %d comparaisons, %d desaccords' % (k, n, coll))
for key in DATA:
    Q = DATA[key][2]
    for orb in ((2, 5), (1, 6), (3, 4)):
        ds = [h[p] + ev(Q, p) for p in pts if (p[0]*p[1]) % 7 in orb]
        best = 0
        for k in range(1, 40):
            if any(d % 2**k == 0 for d in ds): best = k
            else: break
        print('(b) %-6s orbite t=+-%d : 0 atteint mod 2^k pour k <= %d ; v2(d2) max = %d ; plus petit |d2| : %d'
              % (key, orb[0], best, max((d & -d).bit_length()-1 for d in ds if d), min(abs(d) for d in ds if d)))
