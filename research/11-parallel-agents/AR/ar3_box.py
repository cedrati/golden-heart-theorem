"""AR3 : balayage complet d'une boite 1 <= Y <= Ymax, |z| <= X*Y, points admissibles (z, Y premiers entre eux et a 14).
Filtre flottant |d2| < seuil puis confirmation exacte (Fraction, arlib.d2_bhk).  usage : ar3_box.py classe Ymax X seuil [orbite]
orbite = 1 : ne garde que zY = +-2 (mod 7) (orbite de f1 et son image par E, MF)."""
import sys, numpy as np, json
from math import gcd
from arlib import *
from arvec import d2_vec
name = sys.argv[1]; Ymax = int(sys.argv[2]); X = float(sys.argv[3]); thr = float(sys.argv[4]); orb = len(sys.argv) > 5 and sys.argv[5] == '1'
w, V, Q = CLASSES[name]
out = []; cnt = 0; mx_err = 0.0
for Y in range(1, Ymax + 1):
    if Y % 2 == 0 or Y % 7 == 0: continue
    Z = int(X*Y); z = np.arange(-Z, Z + 1, dtype=np.int64)
    m = (z % 2 != 0) & (z % 7 != 0) & (np.gcd(z, Y) == 1)
    if orb: m &= np.isin((z*Y) % 7, (2, 5))
    z = z[m]; cnt += len(z)
    d = d2_vec(Q, z, np.full(len(z), Y))
    for zz in z[np.abs(d) < thr]:
        v = d2_bhk(Q, int(zz), Y); assert v.denominator == 1
        if abs(v) <= thr - 1: out.append((int(v), int(zz), Y))
out.sort(key=lambda t: (abs(t[0]), t[2]))
print('classe %s %s : boite Y <= %d, |z| <= %g Y, orbite seule %s : %d points ; %d avec |d2| <= %d' % (name, w, Ymax, X, orb, cnt, len(out), thr - 1))
json.dump(out, open('ar3_%s_%d_%g.json' % (name, Ymax, X), 'w'))
from collections import Counter
print('valeurs |d2| :', sorted(Counter(abs(t[0]) for t in out).items())[:20])
for v, z, Y in out[:60]:
    print('%8d  z=%7d Y=%6d  x=%9.4f  FC=%s' % (v, z, Y, z/Y, cf(z, Y)))
