"""AR10 : test d'une obstruction candidate : 'les polynomes de famille des jumelles n'ont jamais 3 racines reelles
proches d'entiers'.  On compte, sur le balayage B=6, Lmax=4, les cubiques a 3 racines reelles et la distance minimale
d'une racine reelle a un entier du bon residu (t = t0 mod 14, t >= 1)."""
import sys, itertools
import numpy as np
from ar5lib import *
for name, a0, lo, hi in (('twins', -8, -7.25, -7.13), ('witness', -10, -9.73, -9.60), ('cousin', 5, 5.39, 5.81)):
    w0, V, Q = CLASSES[name]; orbit = {2, 5} if name == 'twins' else None
    n3 = n = 0; dists = []
    for l in range(1, 5):
        for rest in itertools.product(range(1, 7), repeat=l - 1):
            w = [a0] + list(rest); a, b, c, d = Mw(w)
            if not (lo - 0.3 <= a/c <= hi + 0.3): continue
            for tail in [[]] + [[s] for s in range(1, 7)]:
                for t0, co, zs in fam(Q, w, tail, orbit=orbit):
                    if zs == 'IDENTIQUEMENT NUL' or co[3] == 0: continue
                    n += 1
                    r = np.roots([float(co[3]), float(co[2]), float(co[1]), float(co[0])])
                    re = [x.real for x in r if abs(x.imag) < 1e-7*max(1, abs(x))]
                    n3 += len(re) == 3
                    for x in re:
                        if x >= 0.5:
                            k = round((x - t0)/14); dists.append(abs(x - (t0 + 14*k))/14)
    dists.sort()
    print('%-8s : %d cubiques, %d a 3 racines reelles ; 8 plus petites distances (racine reelle -> t du bon residu, en pas de 14) : %s'
          % (name, n, n3, ['%.2e' % d for d in dists[:8]]))
