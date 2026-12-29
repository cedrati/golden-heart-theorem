"""B : verifie (i) signe de la formule de Hecke = signe fastd2 ; (ii) le lemme S(z,14Y) = -7Y(z^3+3/z)/30 mod 49."""
import os, sys, pickle, random
from math import gcd
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 'O'))
from hecke import d2_hecke
from fastd2 import D2
d2 = D2((-575, -232, -518, -209), 28)
g, Vals = pickle.load(open(os.path.join(HERE, '..', 'C', 'vals_1_9_11_2_2_1000.pkl'), 'rb'))
random.seed(2); S = random.sample(Vals, 2000)
print('signe identique :', sum(1 for _, e, N, _c in S if d2_hecke(e, N)[0] == d2(e, N)), '/', len(S))
def Ssum(z, k):
    return sum(j*(2*r**3 - 3*k*r*r + k*k*r) for j in range(1, k) for r in [(z*j) % k])
bad = 0; n = 0
for Y in range(1, 120):
    if gcd(Y, 14) != 1: continue
    for z in range(-60, 61):
        if gcd(z, 14*Y) != 1: continue
        n += 1; k = 14*Y
        lhs = Ssum(z, k) % 49
        rhs = (-7*Y*(z**3 + 3*pow(z, -1, 7))*pow(30, -1, 49)) % 49
        bad += (lhs != rhs)
print('lemme mod 49 :', n, 'cas,', bad, 'echecs')
