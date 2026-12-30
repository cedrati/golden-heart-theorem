"""GAP : bibliotheque.  Reutilise AR/arlib.py (BHK exact, classes) et AR/arvec.py (BHK flottant vectorise).
Pour une classe : E en coordonnees (z, Y) (E_zY), forme E-invariante n(z,Y) = det(E f, f)/28 (signee)."""
import os, sys
from fractions import Fraction as Fr
from math import gcd, isqrt
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'AR'))
from arlib import *          # noqa
from arvec import d2_vec     # noqa

def info(name):
    w, V, Q = CLASSES[name]
    cl = MF.setup(w); E = cl['E']
    def nform(z, Y):
        f = f_of_zY(V, z, Y); return MF.det(MF.app(E, f), f)//28
    # forme quadratique n(z,Y) par 3 points (z,Y) entiers (pas besoin d'admissibilite : formule polynomiale)
    def nraw(z, Y):
        a, b, c, d = V; u, v = 14*z, Y
        f = (d*u - b*v, -c*u + a*v)
        return Fr(MF.det(MF.app(E, f), f), 28)
    a0 = nraw(1, 0); c0 = nraw(0, 1); s = nraw(1, 1)
    N = (a0, s - a0 - c0, c0)
    # E en coordonnees (z,Y) : (14z',Y') = V E V^{-1} (14z, Y)
    a, b, c, d = V; Vi = (d, -b, -c, a)
    Ep = MF.mul(V, MF.mul(E, Vi))
    EzY = (Ep[0], Fr(Ep[1], 14), 14*Ep[2], Ep[3])
    return dict(w=w, V=V, Q=Q, E=E, N=N, EzY=EzY, nform=nform)

def orbit_t(z, Y): t = (z*Y) % 7; return min(t, 7 - t)
