"""Agent QC2 : outils.  Importe ../QC/qclib.py (H, r_H, DATA, rand_gamma), qui importe MU/mulib et MF/mflib.
Action affine de Gamma_0^0(14) sur les formes Q = (A,B,C) mod M : Q -> Q|g + r_g (QC1), en entiers mod M."""
import os, sys, random
from math import gcd
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'QC'))
from qclib import *          # DATA, FERT, STER, H, Y2H, inX, d2_x, rand_gamma, r_H, aff, act, ev, add, sub
import mflib as MF

def actM(Q, g, M):
    A, B, C = Q; a, b, c, d = g
    return ((A*a*a + B*a*c + C*c*c) % M, (2*A*a*b + B*(a*d+b*c) + 2*C*c*d) % M, (A*b*b + B*b*d + C*d*d) % M)

def rand_gamma2(rng, cmax=200, dmax=5000):
    """autre loi de tirage : on choisit a d'abord (a premier a 14c), c = 14 c', puis d = a^{-1} mod c, b = (ad-1)/c."""
    while True:
        c = 14*rng.randint(1, cmax)*rng.choice((1, -1))
        a = rng.randint(-dmax, dmax)
        if gcd(a, 14*c) != 1: continue
        d = pow(a, -1, abs(c)) + abs(c)*rng.randint(-3, 3)
        if (a*d - 1) % c: continue
        b = (a*d - 1)//c
        if b % 14 == 0: return (a, b, c, d)

def genset(kind, seed, n=24):
    rng = random.Random(seed)
    base = [(1, 14, 0, 1), (1, 0, 14, 1), (-1, 0, 0, -1)]
    if kind == 'A': gs = base + [rand_gamma(rng) for _ in range(n)]
    elif kind == 'B': gs = base + [rand_gamma2(rng) for _ in range(n)]
    elif kind == 'C': gs = [rand_gamma2(rng) for _ in range(n)]          # sans T14, L14
    elif kind == 'T': gs = base                                           # T14, L14, -I seulement (diagnostic)
    out = []
    for g in gs:
        a, b, c, d = g; assert a*d - b*c == 1 and b % 14 == 0 and c % 14 == 0
        r = r_H(g); assert all(x.denominator == 1 for x in r)
        out.append((g, tuple(int(x) for x in r)))
    return out

def stepM(Q, gr, M):
    g, r = gr; q = actM(Q, g, M); return ((q[0]+r[0]) % M, (q[1]+r[1]) % M, (q[2]+r[2]) % M)

def orbitM(Q0, M, G):
    Q0 = tuple(int(x) % M for x in Q0); seen = {Q0}; todo = [Q0]
    while todo:
        Q = todo.pop()
        for gr in G:
            q = stepM(Q, gr, M)
            if q not in seen: seen.add(q); todo.append(q)
    return frozenset(seen)

def Qint(key): return tuple(int(x) for x in DATA[key][2])
