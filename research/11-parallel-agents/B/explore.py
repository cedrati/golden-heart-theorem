"""B (3) : parametrisation (z,Y), valuations p-adiques, residus de d2 en fonction de (z,Y) mod p^k."""
import os, sys, pickle
from math import gcd
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'O'))
from fastd2 import D2
E = (-575, -232, -518, -209); m = 28; d2 = D2(E, m)
A = (E[0]-1, E[1], E[2], E[3]-1)
V = (-317, -127, 5, 2)
X = int(sys.argv[1]) if len(sys.argv) > 1 else 400

def vp(n, p):
    if n == 0: return 99
    k = 0
    while n % p == 0: n //= p; k += 1
    return k

pts = []; badpar = 0
for N in range(1, X+1):
    for e in range(-X, X+1):
        if gcd(e, N) != 1: continue
        a, b = A[0]*e+A[1]*N, A[2]*e+A[3]*N
        adm = (a % m == 0 and b % m == 0 and gcd(a//m, b//m) == 1)
        y1, Y = V[0]*e+V[1]*N, V[2]*e+V[3]*N
        par = (y1 % 14 == 0 and gcd(y1//14, 14) == 1 and gcd(Y, 14) == 1)
        if adm != par: badpar += 1
        if adm:
            pts.append((e, N, y1//14, Y, d2(e, N)))
print('X =', X, 'admissibles', len(pts), 'desaccords parametrisation (z,Y) premiers a 14 :', badpar)
out = {}
for p in (2, 3, 5, 7, 11, 13):
    c = Counter(vp(t[4], p) for t in pts); out[p] = c
    print('v_%d(d2) :' % p, sorted(c.items())[:12])
print('zeros :', sum(1 for t in pts if t[4] == 0))
# residu de d2/240 mod 7 contre (z mod 7, Y mod 7)
tab = defaultdict(Counter)
for e, N, z, Y, d in pts:
    tab[(z % 7, Y % 7)][(d//240) % 7] += 1
print('d2/240 mod 7 en fonction de (z mod 7, Y mod 7) :')
for k in sorted(tab): print(k, dict(tab[k]))
tab2 = defaultdict(Counter)
for e, N, z, Y, d in pts:
    tab2[((z*pow(Y, -1, 7)) % 7)][(d//240) % 7] += 1
print('par x = z/Y mod 7 :', {k: dict(v) for k, v in sorted(tab2.items())})
pickle.dump(pts, open(os.path.join(HERE, 'pts_%d.pkl' % X), 'wb'))
