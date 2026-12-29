"""B (1) : reduction de type Hecke de la formule W1, verification exacte.
d2 = m[Psi(w) - Psi(y)] + Qtot(f) + r(f),  y = V f, w = (y1/14, 14 y2), f' = U w, A = U diag(2,392) V.
"""
import os, sys, pickle
from fractions import Fraction as Fr
from math import gcd
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'W'))
from wlib import Eof, Yh_matrix, Psi_cf, yof, mv, mm, det

E = Eof((1, 9, 11, 2, 2)); m = 28
A = [[E[0]-1, E[1]], [E[2], E[3]-1]]

def egcd(a, b):
    if b == 0: return (a, 1, 0) if a >= 0 else (-a, -1, 0)
    g, x, y = egcd(b, a % b); return g, y, x - (a//b)*y

def smith2(A):
    """A = U diag(d1,d2) V, U,V in SL2(Z)"""
    # column op: make first row (g,0) ; then row op
    a, b = A[0]
    g, x, y = egcd(a, b)          # a x + b y = g
    C = [[x, -b//g], [y, a//g]]     # det = (a x + b y)/g = 1
    B = mm(A, C)                     # first row (g, 0)
    c, d = B[1]
    # want left mult L in SL2 making column 1 = (g', 0): gcd(g, c)
    g2, x2, y2 = egcd(B[0][0], c)
    Lm = [[x2, y2], [-c//g2, B[0][0]//g2]]
    B2 = mm(Lm, B)                   # col1 = (g2, 0)
    # now B2 = (g2, u; 0, v) ; if g2 | u, clear with column op
    assert B2[1][0] == 0
    if B2[0][1] % g2 == 0:
        k = B2[0][1]//g2; Cm = [[1, -k], [0, 1]]
        B3 = mm(B2, Cm); C = mm(C, Cm)
    else:
        raise ValueError('need iteration')
    # A C = Lm^{-1} B3 ; B3 diag
    Li = [[Lm[1][1], -Lm[0][1]], [-Lm[1][0], Lm[0][0]]]
    Ci = [[C[1][1], -C[0][1]], [-C[1][0], C[0][0]]]
    D = (B3[0][0], B3[1][1])
    if D[0] < 0:   # flip signs via -I in U and in D... keep det 1: use U*(-I), D*(-1)
        Li = [[-t for t in r] for r in Li]; D = (-D[0], -D[1])
    return Li, D, Ci

U, D, V = smith2(A)
assert mm(mm(U, [[D[0], 0], [0, D[1]]]), V) == A
print('U =', U, 'D =', D, 'V =', V)

def QZ(g):
    yg, G = yof(g); Gi = [[G[1][1], -G[0][1]], [-G[1][0], G[0][0]]]
    return mm(Gi, yg)        # Z(g) = g^{-1} y(g)
def QX(X, v): return det(v, mv(X, v))
tup = lambda M: (M[0][0], M[0][1], M[1][0], M[1][1])
ZU = QZ(tup(U)); ZV = QZ(tup(V))
Yh = Yh_matrix(E)
print('Z(U) =', ZU, '\nZ(V) =', ZV)

def d2_hecke(e, N):
    f = (e, N); fp = mv(A, f)
    if fp[0] % m or fp[1] % m: return None
    fp = (fp[0]//m, fp[1]//m)
    if gcd(*fp) != 1: return None
    y = mv(V, f)
    s = D[1]//m   # 14
    assert y[0] % s == 0
    w = (y[0]//s, s*y[1])
    assert mv(U, w) == fp
    if 0 in (N, fp[1], y[1], w[1]): return None
    F = mv([[E[0], E[1]], [E[2], E[3]]], f)
    core = Psi_cf(*w) - Psi_cf(*y)
    Qtot = m*(QX(ZU, w) + QX(ZV, f)) + det(mv(Yh, F), fp) + 2*det(f, fp)
    small = m*Fr(U[1][0], w[1]*fp[1]) + m*Fr(V[1][0], N*y[1]) - Fr(E[2], N*fp[1])
    return m*core + Qtot + small, core, Qtot, small, w, y

if __name__ == '__main__':
    g, Vals = pickle.load(open(os.path.join(HERE, '..', 'C', 'vals_1_9_11_2_2_1000.pkl'), 'rb'))
    bad = skip = 0
    for d, e, N, cp in Vals:
        r = d2_hecke(e, N)
        if r is None: skip += 1; continue
        if r[0].denominator != 1 or abs(r[0]) != abs(d): bad += 1
    print('checked', len(Vals) - skip, 'skipped', skip, 'mismatches', bad)
