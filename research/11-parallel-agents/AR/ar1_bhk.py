"""AR1 : verification exacte de la formule BHK a deux chaines
   d2 = 1120 [A(z,14Y) - A(14z,Y)] - 25610 z^3/Y + Q_cl(z,Y),  A(h,k) = sum (-1)^(i-1) phi(r_i, r_{i-1})
(a) A_bhk = k^2 s3 (mulib) sur des couples aleatoires ;
(b) d2_bhk = MF.d2 sur les points admissibles de 6 classes de m = 28 (N petit) ;
(c) d2_bhk = d2 de S2 (n, Y_T, d2) apres passage (n,Y_T) -> f : non fait ici, voir ar4 ;
(d) la chaine de f1 et le detail des termes."""
import random, sys
from fractions import Fraction as Fr
from math import gcd
from arlib import *
random.seed(1)
bad = n = 0
for _ in range(3000):
    k = random.randint(1, 10**6); h = random.randint(-10**7, 10**7)
    if gcd(h, k) != 1: continue
    n += 1; bad += A_bhk(h, k) != k*k*s3(h, k)
print('(a) A_bhk(h,k) = k^2 s3(h,k) : echecs %d / %d' % (bad, n))
NB = int(sys.argv[1]) if len(sys.argv) > 1 else 60
for name, (w, V, Q) in CLASSES.items():
    cl = MF.setup(w); bad = n = nonint = 0
    for N in range(1, NB):
        for e in range(-3*N, 3*N):
            f = (e, N)
            if gcd(e, N) != 1 or not MF.admissible(cl, f): continue
            z, Y = zY_of_f(V, f)
            if Y == 0: continue
            if Y < 0: z, Y = -z, -Y          # d2 pair en f
            v = d2_bhk(Q, z, Y); ref = MF.d2(cl, f)
            n += 1; bad += v != ref; nonint += v.denominator != 1
    print('(b) %-8s %-22s d2_bhk = MF.d2 : echecs %d / %d ; non entiers %d' % (name, w, bad, n, nonint))
# random large points, twins: integrality + float agreement
Q = CLASSES['twins'][2]; bad = 0; n = 0; mx = 0.0
for _ in range(2000):
    Y = random.randint(1, 10**9); z = random.randint(-10**9, 10**9)
    if not admissible_zY(z, Y): continue
    v = d2_bhk(Q, z, Y); n += 1
    bad += v.denominator != 1
    mx = max(mx, abs(float(v) - d2_float(Q, z, Y))/max(1.0, abs(float(v))))
print('(b2) jumelles, 10^9 : d2_bhk entier pour (z,Y) admissible : echecs %d / %d ; ecart relatif flottant max %.1e' % (bad, n, mx))
# (d) f1
V = CLASSES['twins'][1]
f1 = (-5, 17); z, Y = zY_of_f(V, f1)
if Y < 0: z, Y = -z, -Y
print('(d) f1 = (-5,17) -> (z,Y) =', (z, Y), ' x =', Fr(z, Y), ' FC(x) =', cf(z, Y), ' d2 =', d2_bhk(Q, z, Y))
for lab, val, pq in terms(Q, z, Y):
    print('     %-6s %-14s %s' % (lab, pq, float(val)))
