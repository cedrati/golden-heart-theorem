"""QC5 : (a) zeros de F_cl = H + Q_cl sur X (|z| <= ZR*Y, Y < YMAX), pour les 6 classes, en coordonnees x = z/Y :
valeurs Y^2 H(x0), Q_cl(z0,Y0), orbite t, fraction continue, valuations ; et points |d2| minimal des jumelles.
(b) 'localite' de Y^2 H mod M : Y^2 H(z/Y) mod M est-il fonction de (z mod L, Y mod L) ?  (test de collision)"""
import sys, time
from collections import defaultdict
from qclib import *
YMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 200
ZR = 45
def cf(x):
    x = Fr(x); out = []
    while True:
        a = x.numerator // x.denominator; out.append(a); x -= a
        if x == 0: return out
        x = 1/x
def val(n, p):
    if n == 0: return 'inf'
    k = 0
    while n % p == 0: n //= p; k += 1
    return k
t0 = time.time()
pts = [(z, Y) for Y in range(1, YMAX) for z in range(-ZR*Y, ZR*Y+1) if inX(z, Y)]
h = {p: int(Y2H(*p)) for p in pts}
print('%d points de X (Y < %d, |z| <= %d Y), %.0f s' % (len(pts), YMAX, ZR, time.time()-t0))
for key in DATA:
    Q = DATA[key][2]; zs = []; best = None
    for (z, Y) in pts:
        d = h[(z, Y)] + ev(Q, (z, Y))
        if d == 0: zs.append((z, Y))
        elif best is None or abs(d) < best[0]: best = (abs(d), z, Y)
    print('\n%s %s : %d zeros ; min |d2| non nul = %d en %s/%s' % (key, DATA[key][0], len(zs), best[0], best[1], best[2]))
    for z, Y in zs[:12]:
        hv = h[(z, Y)]; t = (z*Y) % 7
        print('   x0 = %d/%d  t=%d  cf=%s  Y^2H = %d = -Q ; v2,v3,v5,v7 de Y^2H : %s ; Y^2H/1680 = %s'
              % (z, Y, t, cf(Fr(z, Y)), hv, [val(hv, p) for p in (2, 3, 5, 7)], Fr(hv, 1680)))
# (b) localite
print('\n(b) localite de Y^2 H mod M (collisions : meme (z,Y) mod L, valeurs differentes mod M)')
for M, L in [(16, 16), (32, 32), (32, 64), (3, 3), (9, 9), (5, 5), (25, 25), (7, 7), (49, 49), (49, 7*49), (240*7, 240*7), (1680*2, 3360), (1680*3, 5040), (1680*7, 1680*7)]:
    tab = {}; coll = 0; n = 0
    for (z, Y) in pts:
        k = (z % L, Y % L); v = h[(z, Y)] % M
        if k in tab:
            n += 1
            if tab[k] != v: coll += 1
        else: tab[k] = v
    print('   M=%5d L=%5d : %d comparaisons, %d desaccords -> %s' % (M, L, n, coll, 'LOCAL (dans les bornes)' if coll == 0 else 'non local'))
