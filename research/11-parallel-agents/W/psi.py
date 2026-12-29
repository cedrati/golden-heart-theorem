"""Psi(e/N) = phi(g) - d/N (independant du choix de g) contre la somme de Dedekind-Apostol s_3."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from wlib import *
from math import gcd
def B3(x): return x**3 - Fr(3,2)*x**2 + x/2
def s3(e, N):
    return sum(Fr(j, N)*B3(Fr((e*j) % N, N)) for j in range(1, N))
def Psi(e, N):
    g = gmat(e, N); return phi(g) - Fr(g[3], N)
if __name__ == '__main__':
    import random; random.seed(2)
    res = set()
    for _ in range(300):
        N = random.randint(1, 200); e = random.randint(-3*N, 3*N)
        if gcd(e, N) != 1: continue
        P = Psi(e, N); main = Fr(e**3, 3*N) - Fr(5, 6)*e*N + 40*N*N*s3(e, N)
        res.add(P - main)
    print(sorted(res)[:10], len(res))
