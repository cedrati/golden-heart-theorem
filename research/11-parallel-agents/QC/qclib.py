"""Agent QC : bibliotheque commune.  Importe ../MU/mulib.py (S3) et ../MF/mflib.py (d2 de reference).
Conventions : x = z/Y, V_cl f = (14z, Y) ; F_cl(x) = H(x) + Q_cl(x,1) ; d2 = Y^2 F_cl(z/Y).
Forme = triple (A,B,C) <-> A z^2 + B zY + C Y^2 ; (Q|g)(v) = Q(g v)."""
import os, sys, random
from fractions import Fraction as Fr
from math import gcd
HERE = os.path.dirname(os.path.abspath(__file__))
for p in ('MU', 'MF', 'W', 'C', 'B'):
    sys.path.insert(0, os.path.join(HERE, '..', p))
from mulib import S3, s3
import mflib as MF
act, ev, add, sub = MF.act, MF.ev, MF.add, MF.sub

DATA = {  # mot : (V, Q_cl)  (MF/t5, MU/mu4)
 'jum':  ((1, 9, 11, 2, 2), (1, -101, 0, 1), (-799680, -7578070, -22673280)),
 'mir':  ((1, 2, 2, 11, 9), (133, -1, 1, 0), (767760, -7672150, 25551120)),
 'cous': ((2, 2, 5, 5, 5), (76, -1, 1, 0), (434280, -2455750, 4631592)),
 'tem':  ((1, 1, 1, 2, 1, 2, 1, 2, 6), (1, -136, 0, 1), (-768600, -7685830, -25605720)),
 'c1483':((1, 4, 8, 3, 5), (1, -32, 0, 1), (-120120, -162790, -59640)),
 'c1538':((1, 5, 3, 8, 4), (110, -1, 1, 0), (621600, -5031430, 13581120)),
}
FERT = ['cous', 'tem', 'c1483', 'c1538']; STER = ['jum', 'mir']

def H(x):
    x = Fr(x); return 1120*(196*S3(x/14) - S3(14*x)) - 25610*x**3
def Y2H(z, Y):
    v = Y*Y*H(Fr(z, Y)); return v
def inX(z, Y): return Y != 0 and gcd(z, Y) == 1 and gcd(z*Y, 14) == 1
def d2_x(Q, z, Y):
    return Y2H(z, Y) + ev(Q, (z, Y))

def rand_gamma(rng, cmax=30):
    """element aleatoire de Gamma_0^0(14) = {14|b, 14|c}"""
    while True:
        c = 14*rng.randint(1, cmax)*rng.choice((1, -1)); d = rng.randint(-400, 400)
        if gcd(d, 14*c) != 1: continue
        a = pow(d, -1, 14*abs(c)) + 14*abs(c)*rng.randint(-2, 2)
        if (a*d - 1) % c: continue
        b = (a*d - 1)//c
        if b % 14 == 0: return (a, b, c, d)

def r_H(g):
    """cocycle de H : r_g(x) = (cx+d)^2 H(gx) - H(x), polynome de degre <= 2 (MU3) ; ajuste sur 3 points de X, teste sur 3 autres."""
    a, b, c, d = g
    pts = []; k = 1
    while len(pts) < 6:
        for z in (k, -k):
            Y = 3*k + 2 if k % 2 else 3*k + 4
            for Yc in range(Y, Y+60):
                if inX(z, Yc) and c*z + d*Yc != 0: pts.append((z, Yc)); break
        k += 2
    vals = []
    for z, Y in pts:
        x = Fr(z, Y); U = c*x + d
        vals.append(U*U*H((a*x+b)/U) - H(x))
    from sympy import Matrix, Rational
    M = Matrix([[Fr(z, Y)**2, Fr(z, Y), 1] for z, Y in pts[:3]])
    sol = M.LUsolve(Matrix(vals[:3]))
    r = tuple(Fr(int(s.p), int(s.q)) for s in sol)
    for (z, Y), v in zip(pts[3:], vals[3:]):
        assert r[0]*Fr(z, Y)**2 + r[1]*Fr(z, Y) + r[2] == v
    return r

def aff(Q, g, r):
    """changement de coordonnees x = g x' : Q' = Q|g + r_g"""
    return add(act(Q, g), r)
