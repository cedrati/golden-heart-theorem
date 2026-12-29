import sys,pickle; sys.path.insert(0,'/tmp/agents/C')
from lib import *
from flint import fmpz_poly
from math import gcd
X2=fmpz_poly([1,-2,1])
def jets(D,k=3):
    """coefficients of D/u in powers of delta^2: returns first k"""
    # D/u symmetric Laurent; convert to poly in t=u+1/u then delta^2=t^2-4
    c=D.coeffs(); lo=D.lo()-1; hi=D.hi()-1; assert lo==-hi, (lo,hi)
    # symmetric: f = sum a_j (u^j+u^-j) ; u^j+u^-j = T_j-like in t; use recursion in delta^2 via sympy
    import sympy as sp
    t=sp.symbols('t'); d=sp.symbols('d')
    a={j:c[j-lo] for j in range(lo,hi+1)}
    assert all(a[j]==a[-j] for j in a)
    Pj=[sp.Integer(2),t]
    for j in range(2,hi+1): Pj.append(sp.expand(t*Pj[-1]-Pj[-2]))
    f=a[0]+sum(a[j]*Pj[j] for j in range(1,hi+1))
    g=sp.Poly(sp.expand(f.subs(t,sp.sqrt(d+4))),d)  # f even in t? 
    return [int(g.coeff_monomial(d**i)) for i in range(k)]
if __name__=='__main__':
    w=tuple(map(int,sys.argv[1].split())); NM=int(sys.argv[2]); E=Eof(w); import math; m=math.isqrt(-E[0]-E[3])
    M=Mof(E)
    for N in range(0,NM+1):
        for e in ([1] if N==0 else range(-3*N,3*N+1)):
            if gcd(e,N)!=1: continue
            D,cp=Dc(E,m,M,e,N)
            if cp is None: continue
            if D.iszero(): print((e,N),'ZERO'); continue
            p=D.p//X2
            print((e,N),cf(e,N),cp,int(p(1)), D.p.degree())
