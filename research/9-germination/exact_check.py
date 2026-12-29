import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
# independent exact check (no mod p): integer matrices -> polynomials by Euclid, J and Sigma
import sympy as sp, pickle
from fractions import Fraction as Fr
from math import gcd
u=sp.symbols('u'); mul=lambda A,B:(A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3]); iv=lambda M:(M[3],-M[1],-M[2],M[0]); W=(0,1,1,0);T=(1,1,0,1);S=(0,-1,1,0)
from collections import defaultdict
def rho(M): # Laurent dicts
    def add(p,q,sh,c):
        for k,v in q.items(): p[k+sh]+=c*v
    R=[[defaultdict(int,{0:1}),defaultdict(int)],[defaultdict(int),defaultdict(int,{0:1})]]
    M=tuple(M)
    def rT(k):
        for r in R:
            a,b=r; n=defaultdict(int); add(n,b,-k,1)
            for i in range(abs(k)): add(n,a,(k-1-2*i) if k>0 else (-k-1-2*i),1 if k>0 else -1)
            na=defaultdict(int); add(na,a,k,1); r[0],r[1]=na,n
    def rS():
        for r in R: r[0],r[1]=r[1],defaultdict(int,{k:-v for k,v in r[0].items()})
    while M[2]: 
        q=M[0]//M[2]; rT(q); rS(); M=mul((0,1,-1,0),mul((1,-q,0,1),M))
    if M[0]<0: rS();rS(); M=tuple(-x for x in M)
    rT(M[1]); return R
def cl(p): return {k:v for k,v in p.items() if v}
def JJ(M):
    R=rho(M); p=defaultdict(int,R[1][0])
    for k,v in R[1][1].items(): p[k-1]+=v; p[k+1]-=v
    return cl(p)
Sig=lambda M:cl(rho(M)[1][0])
til=lambda g:mul(mul(W,g),W); I=(1,0,0,1)
d=[r[1:5] for r in pickle.load(open(_os.path.join(RES,'8-lean-tables/data/data.pkl'),'rb'))]
def g(a,s): y=pow(a,-1,s); return (a,(a*y-1)//s,s,y)
st=mul(S,T); shown=0;ok=0
for s,a,b,m in d[:60]:
    A,B=g(a,s),g(b,s); g1=mul(A,iv(st)); 
    # exact normalisation b=a-m ; use rows' own representatives
    h=mul(iv(B),g1); P=mul(mul(h,til(T)),iv(h)); Q=mul(mul(g1,til(mul(mul(iv(B),T),B))),iv(g1))
    assert {k-1:v for k,v in Sig(B).items()}==JJ(A)
    p=q=I; L=[]
    for n in range(3):
        An=mul(mul(mul(iv(q),g1),til(p)),st); Bn=mul(mul(iv(q),B),p)
        if n<2: assert {k-1:v for k,v in Sig(Bn).items()}==JJ(An),(s,a,b,n); ok+=1
        ss=Bn[2]; L.append((abs(ss),An[0]*(1 if ss>0 else -1)%abs(ss),Bn[0]*(1 if ss>0 else -1)%abs(ss))); p=mul(p,P);q=mul(q,Q)
    if s in (5,11,19) or m>3: 
        if shown<8: print((s,a,b),L); shown+=1
print('exact ok',ok)
