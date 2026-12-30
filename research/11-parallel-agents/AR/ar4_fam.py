"""AR4 : familles a un parametre x(t) = [w ; t] (w = prefixe de fraction continue fixe, t dernier quotient partiel).
(z, Y) = t (P, Q) + (P', Q') ou P/Q, P'/Q' sont les deux dernieres reduites de w : une droite du reseau, passant
'pres' de la pointe c0 = P/Q.  Sur chaque classe t = t0 (mod M), d2 est un polynome en t (constat, verifie
exactement sur des points supplementaires ; preuve : loi parabolique V/PARABOLIC.md si c0 admissible, et
argument 'fraction rationnelle a valeurs entieres' en general, cf. rapport).  On cherche ses racines entieres exactes."""
import sys
from fractions import Fraction as Fr
from math import gcd
import sympy as sp
from arlib import *
T = sp.Symbol('t')
def conv(w):
    p0, q0, p1, q1 = 1, 0, w[0], 1
    for a in w[1:]:
        p0, q0, p1, q1 = p1, q1, a*p1 + p0, a*q1 + q0
    return (p1, q1), (p0, q0)
def family(Q, w, M=28, deg=3, extra=4, tmin=1, orbit=True):
    """renvoie liste de (t0, polynome en t ou None, racines entieres t >= tmin, n_points_verifies)"""
    (P, Qd), (P1, Q1) = conv(w)
    res = []
    for t0 in range(tmin, tmin + M):
        pts = []
        t = t0
        while len(pts) < deg + 1 + extra and t < tmin + M*60:
            z, Y = t*P + P1, t*Qd + Q1
            if Y < 0: z, Y = -z, -Y
            if Y > 0 and admissible_zY(z, Y) and (not orbit or (z*Y) % 7 in (2, 5)):
                pts.append((t, d2_bhk(Q, z, Y)))
            t += M
        if len(pts) < deg + 1 + extra: continue
        poly = sp.interpolate([(a, sp.Rational(b.numerator, b.denominator)) for a, b in pts[:deg + 1]], T)
        ok = all(poly.subs(T, a) == sp.Rational(b.numerator, b.denominator) for a, b in pts[deg + 1:])
        if not ok: res.append((t0, None, None, len(pts))); continue
        roots = [r for r in sp.Poly(poly, T).ground_roots() if r.is_integer and r >= tmin and (r - t0) % M == 0] if poly != 0 else ['identiquement nul']
        res.append((t0, sp.expand(poly), roots, len(pts)))
    return res
if __name__ == '__main__':
    name = sys.argv[1]; w = [int(a) for a in sys.argv[2].split(',')]
    for r in family(CLASSES[name][2], w, orbit=(name == 'twins')):
        print(r)
