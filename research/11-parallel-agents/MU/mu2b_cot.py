"""MU2b : (1/2) sum_{k ne divise pas l} cot(pi l h/k)/l^3 = Im du terme constant radial ; rapport a s3(h,k) (mpmath, 30 chiffres ; s3 converti en float)."""
import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mulib import s3_direct as s3hk
from mpmath import mp, mpf, cot, pi, polylog, exp, mpc, zeta, nsum
mp.dps=30
from fractions import Fraction as Fr
def imC(h,k):
    # (1/2) sum_{l, k not | l} cot(pi l h/k)/l^3 = (1/2) sum_{r=1}^{k-1} cot(pi r h/k) * sum_{n=0}^inf [1/(nk+r)^3]
    tot=mpf(0)
    for r in range(1,k):
        tot+=cot(pi*r*h/k)*zeta(3,mpf(r)/k)/k**3
    return tot/2
for h,k in [(1,2),(1,3),(1,5),(2,5),(3,7),(5,17),(-41,9),(4,9)]:
    v=imC(h%k,k)/pi**3; s=s3hk(h%k,k)
    print(h,k, v, float(s), v/float(s) if s else None)
