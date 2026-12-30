"""AR8 : polynomes de famille des zeros primitifs fertiles et des quasi-zeros des jumelles (|d2| = 1680), avec racines."""
import numpy as np, sympy as sp
from ar5lib import *
T = sp.Symbol('t')
cases = [('witness', [-10, 3, 1], 24, []), ('witness', [-10, 2, 1, 1], 24, []), ('witness', [-10], 3, [1, 2]), ('witness', [-10, 2], 1, [1, 2]),
         ('witness', [-10, 3, 1], 2, []), ('cousin', [5, 2], 2, []), ('cousin', [5, 1], 4, []), ('cousin', [5, 2, 2], 5, [3, 3]),
         ('twins', [-8, 1, 3], 4, []), ('twins', [-8, 1, 6], 2, []), ('twins', [-8, 1, 3, 8, 1], 4, []), ('twins', [-8, 1, 3, 3, 5, 1], 4, []),
         ('twins', [-8, 1, 6, 3, 3, 1], 4, []), ('twins', [-8, 1, 3, 2, 1, 1, 1, 2], 2, []), ('twins', [-8, 1, 3], 8, [1, 4]),
         ('twins', [-8, 1, 3, 4], 1, []), ('twins', [-8, 1, 3, 4], 2, [])]
for name, w, t, tail in cases:
    Q = CLASSES[name][2]
    z, Y = point(w, t, tail)
    for t0, c, zs in fam(Q, w, tail):
        if (t - t0) % 14: continue
        poly = sum(sp.Rational(x.numerator, x.denominator)*T**k for k, x in enumerate(c))
        rts = [complex(r) for r in sp.Poly(poly, T).nroots()] if poly.free_symbols else []
        a, b, cc, d = Mw(w)
        print('%-8s [%s ; t=%d, %s]  x=%d/%d d2=%s  pointe %d/%d : d2(t) = %s ; racines %s ; zeros entiers %s'
              % (name, ','.join(map(str, w)), t, tail, z, Y, peval(c, t), a, cc, sp.factor(poly),
                 ['%.3f' % r.real if abs(r.imag) < 1e-9 else '%.2f%+.2fi' % (r.real, r.imag) for r in rts], zs))
