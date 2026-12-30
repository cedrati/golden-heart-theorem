"""AR11 : les polynomes de famille ont-ils une racine RATIONNELLE (pas forcement entiere, pas forcement du bon residu) ?
Test d'une obstruction candidate 'les cubiques des jumelles sont irreductibles sur Q'.  Balayage B=6, Lmax=4."""
import itertools, sympy as sp
from ar5lib import *
T = sp.Symbol('t')
for name, a0, lo, hi in (('twins', -8, -7.25, -7.13), ('witness', -10, -9.73, -9.60), ('cousin', 5, 5.39, 5.81)):
    w0, V, Q = CLASSES[name]; orbit = {2, 5} if name == 'twins' else None
    n = nr = nri = 0; ex = []
    for l in range(1, 5):
        for rest in itertools.product(range(1, 7), repeat=l - 1):
            w = [a0] + list(rest); a, b, c, d = Mw(w)
            if not (lo - 0.3 <= a/c <= hi + 0.3): continue
            for tail in [[]] + [[s] for s in range(1, 7)]:
                for t0, co, zs in fam(Q, w, tail, orbit=orbit):
                    if zs == 'IDENTIQUEMENT NUL': continue
                    P = sp.Poly(sum(sp.Rational(x.numerator, x.denominator)*T**k for k, x in enumerate(co)), T)
                    if P.degree() < 1: continue
                    n += 1
                    rr = [r for r in sp.roots(P, filter='Q').keys()]
                    if rr:
                        nr += 1
                        if any(r.is_integer for r in rr): nri += 1
                        if len(ex) < 4: ex.append((w, tail, t0, rr))
    print('%-8s : %d polynomes ; avec racine rationnelle : %d (dont entiere, tout residu : %d) ; exemples %s' % (name, n, nr, nri, ex))
