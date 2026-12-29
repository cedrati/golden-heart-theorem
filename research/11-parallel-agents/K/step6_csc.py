"""S22(a,c) et la somme des carres des torsions de Reidemeister de L(c,a) : sum_k csc^2(pi k/c) csc^2(pi k a/c). Ajustement exact (valeurs flottantes arrondies)."""
from step4e import S22
from fractions import Fraction as F
from math import gcd, sin, pi
import numpy as np
rows=[];t=[]
for c in range(3,60):
    for a in range(1,c):
        if gcd(a,c)!=1: continue
        cs=sum(1/(sin(pi*k/c)**2*sin(pi*k*a/c)**2) for k in range(1,c))
        rows.append([float(c**3*S22(a,c)), c**4, c**2, 1.0]); t.append(cs)
X=np.array(rows); t=np.array(t); sol=np.linalg.lstsq(X,t,rcond=None)[0]
print('sum csc^2 csc^2 = %.10f c^3 S22 + %.10f c^4 + %.10f c^2 + %.10f'%tuple(sol), ' residu max',np.abs(X@sol-t).max())
