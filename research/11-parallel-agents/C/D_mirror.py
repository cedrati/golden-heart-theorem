"""The whole polynomial D_c(u) = det(M v_c, v_c') under c -> E.c (open class (1,9,11,2,2), E = hW).
Claim tested: D_{E.c}(u) = sigma * u^k * D_c(1/u), i.e. the coefficients of D_{E.c} are those of D_c in reverse
order, with sigma = -1 when E.c had to be turned around to get a positive denominator and +1 otherwise.
Consequence: the coefficient d2 of the double zero at u = 1 is the same up to sign, which explains d2_orbits.txt.
Uses lib.py of agent C (python-flint). Run: python3 D_mirror.py (a few minutes). Output: D_mirror.txt"""
import os, sys, math
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from lib import Mof, Dc, cprime
E = (-575, -232, -518, -209); m = 28; M = Mof(E)
C = Counter(); cnt = 0
for N in range(1, 140):
    for e in range(-2*N, 2*N):
        if math.gcd(e, N) != 1 or cprime(E, m, e, N) is None: continue
        X, Y = E[0]*e+E[1]*N, E[2]*e+E[3]*N; k = math.gcd(X, Y); X //= k; Y //= k; flip = Y < 0
        if flip: X, Y = -X, -Y
        P, _ = Dc(E, m, M, e, N); Q, _ = Dc(E, m, M, X, Y)
        a, b = P.coeffs(), Q.coeffs()
        r = '+ reversed' if b == a[::-1] else '- reversed' if b == [-x for x in a[::-1]] else 'NONE'
        C[('flipped' if flip else 'not flipped', r)] += 1; cnt += 1
    if cnt >= 120: break
print(cnt, 'admissible c with denominator up to', N)
for k, n in sorted(C.items()): print(n, k)
