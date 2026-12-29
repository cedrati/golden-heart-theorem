"""Etape 3 : d2(c) = (n/2) * [kappa2(Sigma_B) - kappa2(J_A)], kappa2 = (d/dx)^2 log f(e^x) en x=0 (invariant par unites u^k).
n = Sigma_B(1) = J_A(1). Verification exacte contre la valeur d2 du pkl (jumelles) et contre le jet direct (classes fertiles)."""
from klib import *
from fractions import Fraction as F
import pickle, random, os
from step1_identity import setup, AB
def moments(P):
    c=P.coeffs(); lo=P.lo()
    m0=sum(c); m1=sum(x*(lo+i) for i,x in enumerate(c)); m2=sum(x*(lo+i)**2 for i,x in enumerate(c))
    return m0,m1,m2
def kappa(P):
    m0,m1,m2=moments(P); return m0, F(m1,m0), F(m2,m0)-F(m1,m0)**2
def d2_from_D(D):
    # D = (u-1)^2 Q ; d2 = Q(1) = (1/2) D''(1) in x = log u  (D''_x(0) = sum c k^2 when D(1)=D'(1)=0)
    m0,m1,m2=moments(D); assert m0==0 and m1==0; return F(m2,2)
if __name__=='__main__':
    HERE=os.path.dirname(os.path.abspath(__file__))
    g,V=pickle.load(open(os.path.join(HERE,'../C/vals_1_9_11_2_2_1000.pkl'),'rb'))
    E,m,M,h=setup((1,9,11,2,2))
    random.seed(1); bad=0; out=[]
    for v,e,N,cpp in random.sample(V,300):
        cp,A,B=AB(E,m,h,e,N)
        nS,k1S,k2S=kappa(Sig(B)); nJ,k1J,k2J=kappa(U*Jw(A))
        assert nS==nJ and k1S==k1J      # ordre 0 et 1
        d2=F(nS,2)*(k2S-k2J)
        D=Sig(B)-U*Jw(A)
        bad+= not(d2==d2_from_D(D) and abs(d2)==abs(v))
    print('jumelles : 300 c, desaccords |d2| =',bad)
    for w in [(1,3,3),(1,2,2),(3,3,3)]:
        E,m,M,h=setup(w); tot=0; bad=0; z=0
        from math import gcd
        for N in range(1,30):
            for e in range(-3*N,3*N+1):
                if gcd(e,N)!=1: continue
                r=AB(E,m,h,e,N)
                if r is None: continue
                cp,A,B=r; D=Sig(B)-U*Jw(A)
                nS,k1S,k2S=kappa(Sig(B)); nJ,k1J,k2J=kappa(U*Jw(A))
                d2=F(nS,2)*(k2S-k2J); tot+=1; bad+= d2!=d2_from_D(D); z+= (d2==0)
        print(w,'c admissibles',tot,'desaccords',bad,'zeros de d2',z)
