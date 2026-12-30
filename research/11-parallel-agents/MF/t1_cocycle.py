"""T1 : (a) P est un cocycle et coincide avec phi de W ; (b) d2 (forme P) = d2_closed de W ;
(c) d2(gamma f) - d2(f) = C~_gamma(f) pour gamma dans Gamma', f admissible (exact)."""
import random, sys
from fractions import Fraction as Fr
from math import gcd
from mflib import *
from wlib import phi, d2_closed
random.seed(1)

def rand_sl2(B=30):
    while True:
        a, c = random.randint(-B, B), random.randint(-B, B)
        if gcd(a, c) == 1: break
    g = gof((a, c)); k = random.randint(-B, B)
    return mul(g, Tq(k))

bad = 0
for _ in range(500):
    g, h = rand_sl2(), rand_sl2()
    if P(mul(g, h)) != add(act(P(g), h), P(h)): bad += 1
    if P(g)[0] != phi(g): bad += 1
print('(a) cocycle P et phi=P(e1): echecs', bad, '/ 1000')

cl = setup((1, 9, 11, 2, 2))
print('E =', cl['E'], 'm =', cl['m'], 'q =', cl['q'])
# points admissibles
adm = []
for N in range(1, 400):
    for e in range(-3*N, 3*N):
        if gcd(e, N) == 1 and admissible(cl, (e, N)): adm.append((e, N))
print('admissibles N<400 :', len(adm))
bad = n = 0
for f in random.sample(adm, 400):
    fp = app(cl['A'], f)
    if fp[1] == 0: continue
    a = d2(cl, f); b = d2_closed(cl['E'], cl['m'], f[0], f[1])[0]
    n += 1; bad += (a != b)
print('(b) d2 forme P vs d2_closed W :', bad, 'echecs /', n)
vals = sorted(abs(d2(cl, f)) for f in adm)
print('    min |d2| sur ces points :', vals[0], ' entiers :', all(v.denominator == 1 for v in vals))

# Gamma' : V^{-1} Gamma^0(196) V, V de la forme de Smith (agent B)
V = (-317, -127, 5, 2); Vi = (2, 127, -5, -317)
def rand_gamma0up(N=196, B=20):
    while True:
        a = random.randint(-B, B); bp = random.randint(-B, B)
        b = N*bp
        if gcd(a, b) == 1: break
    # a d - b c = 1
    def eg(x, y):
        if y == 0: return (x, 1, 0)
        g_, u, w = eg(y, x % y); return (g_, w, u-(x//y)*w)
    g_, u, w = eg(a, b)
    if g_ < 0: u, w = -u, -w
    d, c = u, -w
    k = random.randint(-B, B); d += k*b; c += k*a
    return (a, b, c, d)
bad = n = notin = 0
for _ in range(300):
    gam = mul(Vi, mul(rand_gamma0up(), V))
    if not inGammaR(cl, gam): notin += 1; continue
    f = random.choice(adm); gf = app(gam, f)
    if app(cl['A'], gf)[1] == 0 or app(cl['A'], f)[1] == 0: continue
    lhs = d2(cl, gf) - d2(cl, f); rhs = ev(Ctilde(cl, gam), f)
    n += 1; bad += (lhs != rhs)
print('(c) Gamma\' = V^-1 Gamma^0(196) V : elements hors Gamma\' :', notin)
print('    d2(gamma f) - d2(f) = C~_gamma(f) : echecs', bad, '/', n)
# controle negatif : avec gamma dans Gamma^0(14) mais pas Gamma^0(196), gamma preserve-t-il l'admissibilite ?
cnt = adm_ok = 0
for _ in range(200):
    gam = mul(Vi, mul(rand_gamma0up(14), V))
    if inGammaR(cl, gam): continue
    f = random.choice(adm); cnt += 1; adm_ok += admissible(cl, app(gam, f))
print('    Gamma^0(14) hors Gamma^0(196) : admissibilite preservee', adm_ok, '/', cnt)
