import pickle
from phlib import *
from fractions import Fraction as Fr
def Bpoly(j):
    import sympy as sp
    x=sp.symbols('x'); return sp.lambdify(x,sp.bernoulli(j,x),'sympy'),sp.Poly(sp.bernoulli(j,x),x)
import sympy as sp
X=sp.symbols('x'); BP={j:[Fr(int(sp.Rational(cf).p),int(sp.Rational(cf).q)) for cf in sp.Poly(sp.bernoulli(j,X),X).all_coeffs()[::-1]] for j in range(1,9)}
def Bv(j,r,c):
    if j==1 and r==0: return Fr(0)
    x=Fr(r,c); return sum(cf*x**i for i,cf in enumerate(BP[j]))
rows=[];ys=[];info=[]
for c in range(5,44):
    tab={j:[Bv(j,r,c) for r in range(c)] for j in range(1,8)}
    for a in range(1,c):
        if gcd(a,c)!=1: continue
        kS,kJ,_,_=kap(a,c,4)
        S={(j,k):sum(tab[j][i]*tab[k][(a*i)%c] for i in range(c)) for j in range(1,8) for k in range(1,8) if (j+k)%2==0 and j+k<=8}
        rows.append(S); ys.append(kS[4]); info.append((a,c))
pickle.dump((rows,ys,info),open('raw_4_S.pkl','wb'))
