"""verifie exactement : Psi (mot de rho) = Psi_cf (fraction continue reguliere) = e^3/(3N)-5eN/6+40N^2 s_3(e,N)"""
import os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from wlib import *
from psi import s3
from math import gcd
random.seed(5); n1 = n2 = 0; bad1 = bad2 = 0
for _ in range(3000):
    N = random.randint(1, 3000); e = random.randint(-5*N, 5*N)
    if gcd(e, N) != 1: continue
    n1 += 1; bad1 += Psi(e, N) != Psi_cf(e, N)
    if N < 400:
        n2 += 1; bad2 += Psi(e, N) != Fr(e**3, 3*N) - Fr(5, 6)*e*N + 40*N*N*s3(e, N)
print('Psi vs Psi_cf:', n1, 'tests,', bad1, 'echecs ; Psi vs s3 :', n2, 'tests,', bad2, 'echecs')
