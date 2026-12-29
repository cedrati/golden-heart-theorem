"""Etape 4 : kappa2 de Sigma(g) et de J(g) comme sommes de Dedekind-Apostol s3 + polynome.
Ajustement exact (sympy) sur un ensemble d'entrainement, verification exacte sur un ensemble test disjoint."""
from klib import *
from step3_kappa import kappa
from fractions import Fraction as F
from math import gcd
import sympy as sp, random
def B3(x):  # Bernoulli periodique B3bar
    x=x-(x.numerator//x.denominator); return x**3-F(3,2)*x**2+F(1,2)*x
def s3(h,k): return sum(F(j,k)*B3(F(h*j,k)) for j in range(1,k))
def ded(h,k):
    def saw(x):
        if x.denominator==1: return F(0)
        return x-(x.numerator//x.denominator)-F(1,2)
    return sum(saw(F(j,k))*saw(F(h*j,k)) for j in range(1,k))
def feats(a,b,c,d):
    return [c*c*s3(a,c), c*c*s3(d,c), F(a*a),F(d*d),F(a*d),F(c*c),F(1), c*c*ded(a,c), c*c*ded(a,c)**2, F(a**3,c), F(d**3,c), F(a*c), F(d*c)]
names=['c^2 s3(a,c)','c^2 s3(d,c)','a^2','d^2','ad','c^2','1','c^2 s(a,c)','c^2 s(a,c)^2','a^3/c','d^3/c','ac','dc']
def data(which,cs,rng):
    rows=[]
    for c in cs:
        for a in range(1,c):
            if gcd(a,c)!=1: continue
            d=pow(a,-1,c); b=(a*d-1)//c; g=(a,b,c,d)
            P=Sig(g) if which=='Sig' else Jw(g)
            n,k1,k2=kappa(P)
            rows.append((feats(*g), F(c*c)*k2))
    return rows
def fit(which):
    tr=data(which,range(3,26),None); te=data(which,range(26,45),None)
    X=sp.Matrix([[sp.Rational(x.numerator,x.denominator) for x in r[0]] for r in tr]); y=sp.Matrix([sp.Rational(r[1].numerator,r[1].denominator) for r in tr])
    sol=(X.T*X).LUsolve(X.T*y)
    res=X*sol-y
    tbad=0
    for f,t in te:
        val=sum(sp.Rational(x.numerator,x.denominator)*s for x,s in zip(f,sol))
        tbad+= val!=sp.Rational(t.numerator,t.denominator)
    print(which,'residu max train',max(abs(r) for r in res),' test : echecs',tbad,'/',len(te))
    print('   coefficients:',{n:s for n,s in zip(names,sol) if s!=0})
if __name__=='__main__':
    fit('Sig'); fit('J')
