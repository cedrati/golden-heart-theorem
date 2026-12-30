"""T4 : les 6 classes de pointes admissibles de Gamma' (jumelles) : invariant t = zY mod 7 (agent B),
d2/240 mod 7 par classe, et action de E sur les classes."""
from fractions import Fraction as Fr
from math import gcd
from collections import defaultdict
from mflib import *
cl = setup((1, 9, 11, 2, 2)); A = cl['A']; E = cl['E']
V = (-317, -127, 5, 2)
reps = [(1, 0, 0, 1)]; todo = [(1, 0, 0, 1)]; trans = {}
def same(g, h): return inGammaR(cl, mul(g, tuple(int(x) for x in inv(h))))
def find(g):
    for i, h in enumerate(reps):
        if same(g, h): return i
while todo:
    g = todo.pop(); i = reps.index(g)
    for sn, s in (('S', S), ('T', Tq(1))):
        h = mul(g, s); j = find(h)
        if j is None: reps.append(h); todo.append(h); j = len(reps)-1
        trans[(i, sn)] = j
cusp_of = {}; nc = 0
for i in range(len(reps)):
    if i in cusp_of: continue
    j = i
    while True:
        cusp_of[j] = nc; j = trans[(j, 'T')]
        if j == i: break
    nc += 1
def cid(f): return cusp_of[find(gof(f))]
data = defaultdict(list)
for N in range(1, 90):
    for e in range(-N, 2*N):
        f = (e, N)
        if gcd(e, N) == 1 and admissible(cl, f) and app(A, f)[1] != 0:
            y = app(V, f); z, Y = y[0]//14, y[1]
            t = (z*Y) % 7
            d = d2(cl, f); assert d.denominator == 1 and int(d) % 240 == 0
            Ef = app(E, f)
            data[cid(f)].append((t, (int(d)//240) % 7, abs(int(d)), cid(Ef) if app(A, Ef)[1] != 0 else None))
for c in sorted(data):
    v = data[c]
    print('classe %2d : %3d points, t=zY mod 7 : %s, d2/240 mod 7 : %s, min|d2| = %d, E envoie vers %s'
          % (c, len(v), sorted(set(x[0] for x in v)), sorted(set(x[1] for x in v)), min(x[2] for x in v),
             sorted(set(x[3] for x in v if x[3] is not None))))
