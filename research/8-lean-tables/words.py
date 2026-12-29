import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
import sys,os; sys.argv=['x','1']; os.chdir(_os.path.join(RES,'2-heart'))
sys.path[:0]=[_os.path.join(RES,'2-heart'),_os.path.join(RES,'3-lambda'),_os.path.join(RES,'1-slope-and-core'),_os.path.join(RES,'8-lean-tables')]
exec(open(_os.path.join(RES,'8-lean-tables/seeds.py')).read().split("print(len(Cn)")[0].split("exec(open(")[0]); 
exec(open('census_inf.py').read().split("res={}; st=Counter()")[0])
import pickle
from math import isqrt
from fractions import Fraction as Fr
rows=pickle.load(open(_os.path.join(RES,'8-lean-tables/data/seeds.pkl'),'rb'))
iv=lambda M:(M[3],-M[1],-M[2],M[0]); I=(1,0,0,1)
def seed(a,b,s):
    k=lambda x,g:mul((1,(x-g[0])//s,0,1),g)
    A=k(a,gam(a,s)); B=k(b,gam(b,s)); return mul(mul(A,Ti),Si),B
def Ep(g1,g2): return mul(mul(iv(g2),g1),W)
def reduce(E):
    """returns path: list of (P,Q)->M with x = M y ; dict of states in the cycle"""
    a,b,c,d=E; t=a+d; D=t*t+4
    if t<0: a,b,c,d=-a,-b,-c,-d
    Pp,Q=a-d,2*c; r=isqrt(D); M=I; seen={}; seq=[]
    while (Pp,Q) not in seen:
        seen[(Pp,Q)]=len(seq); seq.append(((Pp,Q),M))
        q=(Pp+r)//Q if Q>0 else (Pp+r+1)//Q
        M=mul(M,(q,1,1,0)); Pp=q*Q-Pp; Q=(D-Pp*Pp)//Q
    return dict(seq[seen[(Pp,Q)]:])
def ginv(M): d=M[0]*M[3]-M[1]*M[2]; return (d*M[3],-d*M[1],-d*M[2],d*M[0])
def conj(Er,E0):  # h in SL2 with h Er h^-1 = E0
    A,B=reduce(Er),reduce(E0); out=[]
    for st,M in A.items():
        if st in B:
            h=mul(B[st],ginv(M))
            if h[0]*h[3]-h[1]*h[2]==-1: h=mul(E0,h)
            assert mul(mul(h,Er),ginv(h)) in (E0,),(Er,E0); out.append(h); 
            if len(out)>=2: break
    return out
def word(M):
    M0=tuple(M)
    """[k0,k1,..]: M = T^k0 S T^k1 S ..."""
    o=[]; M=tuple(M)
    while M[2]!=0:
        a,c=M[0],M[2]; q=round(Fr(a,c)); o.append(q); A=(a-q*c,M[1]-q*M[3]); M=(M[2],M[3],-A[0],-A[1])
    e=M[0]
    # M = e*T^n ; S^2=-1, S^4=1
    n=M[1]*e
    if e==-1: o+= [0,0]
    if n: o+=[n,0,0,0]
    P=I
    for k in o: P=mul(mul(P,(1,k,0,1)),(0,-1,1,0))
    assert P==M0,(P,M0)
    return o,P
cost=lambda w:sum(map(abs,w))
