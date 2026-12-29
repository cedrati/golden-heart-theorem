"""Verifie : kappa3 = formule de sym3.py avec g00=Phi1(S g), g11=Phi1(g S), g10=Phi1(g) (lemme de P)."""
from phlib import *
from plib import Phi1, mul, Sm
import random
random.seed(3); bad=0; N=0
for _ in range(300):
    c=random.randrange(3,60); a=random.randrange(-80,80)
    if gcd(a,c)!=1: continue
    g=mk(a,c); a_,b,c_,d=g
    g10=Phi1(g); g00=Phi1(mul(Sm,g)); g11=Phi1(mul(g,Sm))
    k3J=-(2*a**3-5*a*c**2-6*a*c*g10+6*a-5*c**2*d+6*c**2*g00+6*c**2*g11-6*c*d*g10+2*d**3+6*d)/Fr(c**3)
    k3S=-(2*a**3-5*a*c**2-6*a*c*g10-6*a+5*c**2*d+6*c**2*g00-6*c**2*g11+6*c*d*g10-2*d**3+6*d)/Fr(c**3)
    kS,kJ,_,_=kap(a,c,3); N+=1
    if kS[3]!=k3S or kJ[3]!=k3J: bad+=1
print(N,'matrices, echecs',bad)
