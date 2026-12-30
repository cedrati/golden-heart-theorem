"""AR5 : familles x(t) = [w ; t, tail] (t quotient partiel libre).  (z, Y) depend lineairement de t :
(z, Y) = M_w . (t p + q, p) avec (p, q) = (num, den) de [tail] ((1, 0) si tail vide).
Le pas t -> t + 14 est l'element parabolique de SL2(Z) fixant la pointe [w] (= M_w e1), et il est dans
Gamma_0^0(14) (coordonnees (z,Y)) : d2 est donc, sur chaque classe t = t0 mod 14, la somme d'un cocycle
quadratique le long d'une progression : un polynome de degre <= 3 en t (preuve ecrite au rapport, AR5)."""
from fractions import Fraction as Fr
from math import gcd, floor, ceil
import numpy as np
from arlib import *
def Mw(w):
    a, b, c, d = 1, 0, 0, 1
    for q in w:
        a, b, c, d = a*q + b, a, c*q + d, c
    return (a, b, c, d)
def tailv(tail):
    if not tail: return (1, 0)
    a, b, c, d = Mw(tail); return (a, c)
def point(w, t, tail):
    a, b, c, d = Mw(w); p, q = tailv(tail)
    u, v = t*p + q, p
    z, Y = a*u + b*v, c*u + d*v
    if Y < 0 or (Y == 0 and z < 0): z, Y = -z, -Y
    return z, Y
def interp(pts):
    """coefficients exacts (c0..c3) du polynome de degre <= 3 par 4 points (Lagrange, Fraction)"""
    xs = [Fr(a) for a, _ in pts]; ys = [Fr(b) for _, b in pts]
    coef = [Fr(0)]*4
    for i in range(4):
        num = [Fr(1)]; den = Fr(1)
        for j in range(4):
            if j == i: continue
            num = [Fr(0)] + num
            for k in range(len(num) - 1): num[k] -= xs[j]*num[k + 1]
            den *= xs[i] - xs[j]
        for k in range(4): coef[k] += ys[i]*num[k]/den
    return coef
def peval(c, t): return c[0] + c[1]*t + c[2]*t*t + c[3]*t**3
def fam(Q, w, tail, M=14, tmax=10**15, orbit=None, extra=3):
    """pour chaque t0 mod M : (t0, coeffs, liste des t >= 1 du bon residu avec d2 = 0, points admissibles ?)
    orbit : None (tout admissible) ou ensemble de residus zY mod 7."""
    out = []
    for t0 in range(1, M + 1):
        z, Y = point(w, t0, tail)
        if Y == 0 or not admissible_zY(z, Y): continue
        if orbit is not None and (z*Y) % 7 not in orbit: continue
        ts = [t0 + M*k for k in range(4 + extra)]
        pts = []
        for t in ts:
            z, Y = point(w, t, tail)
            assert admissible_zY(z, Y)
            pts.append((t, d2_bhk(Q, z, Y)))
        c = interp(pts[:4])
        assert all(peval(c, t) == v for t, v in pts[4:]), (w, tail, t0)
        zeros = []
        if all(x == 0 for x in c): zeros = 'IDENTIQUEMENT NUL'
        else:
            cc = [float(x) for x in c]
            while cc and cc[-1] == 0: cc.pop()
            rts = np.roots(cc[::-1]) if len(cc) > 1 else []
            for r in rts:
                if abs(r.imag) > 1e-6*max(1, abs(r)): continue
                r = r.real
                for t in range(int(floor(r)) - 2, int(ceil(r)) + 3):
                    if t >= 1 and (t - t0) % M == 0 and peval(c, t) == 0 and t not in zeros: zeros.append(t)
        out.append((t0, c, zeros))
    return out
