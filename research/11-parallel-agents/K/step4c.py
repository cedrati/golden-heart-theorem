"""Ajustement de c*y21 (donc de c^2 kappa2(Sigma) et c^2 kappa2(J)) sur s3 + monomes ; entrainement c<30, test exact 30<=c<70."""
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','O'))
from fastd2 import yword6
from step4_fit import s3, ded, kappa
from klib import *
from fractions import Fraction as F
from math import gcd
import sympy as sp, itertools
mons=[(i,j,k) for i in range(4) for j in range(4) for k in range(-1,4) if i+j+k<=3 and i+j+k>=0]
def fe(a,b,c,d):
    return [F(c**3)*s3(a,c), F(c**3)*s3(d,c)]+[F(a**i*d**j)*(F(c)**k) for i,j,k in mons]
nm=['c^3 s3(a,c)','c^3 s3(d,c)']+['a^%d d^%d c^%d'%m for m in mons]
def rows(cr,which):
    out=[]
    for c in cr:
        for a in range(1,c):
            if gcd(a,c)!=1: continue
            d=pow(a,-1,c); b=(a*d-1)//c; g=(a,b,c,d)
            if which=='y': G,Y6=yword6(g); t=F(c*Y6[2],6)
            elif which=='Sig': t=F(c**3)*kappa(Sig(g))[2]
            else: t=F(c**3)*kappa(Jw(g))[2]
            out.append((fe(*g),t))
    return out
def R(x): return sp.Rational(x.numerator,x.denominator)
def run(which):
    tr=rows(range(3,30),which); te=rows(range(30,70),which)
    X=sp.Matrix([[R(x) for x in f] for f,_ in tr]); y=sp.Matrix([R(t) for _,t in tr])
    # exact solve via rref of augmented system (consistent?)
    sol,params=X.gauss_jordan_solve(y)
    sol=sol.subs({p:0 for p in params})
    bad=sum(1 for f,t in te if sum(R(x)*s for x,s in zip(f,sol))!=R(t))
    print(which,': test echecs',bad,'/',len(te),' params libres',len(params))
    print('  ',{n:s for n,s in zip(nm,sol) if s!=0})
if __name__=='__main__':
    for w in ['y','Sig','J']:
        try: run(w)
        except ValueError as ex: print(w,'systeme incompatible (pas de formule de cette forme)',ex)
