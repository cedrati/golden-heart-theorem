"""Independent check of the intertwining X rho(P) = rho(Q) X, with exact Laurent polynomials (no Lean, no modular arithmetic).
Two controls: random pairs that are NOT coincidences must fail, and the abstract identity is tested on random pairs.
Python 3, no library:  python3 check_germ.py"""
import random
from math import gcd
random.seed(29)
def pm(p,q):
    r={}
    for a,x in p.items():
        for b,y in q.items(): r[a+b]=r.get(a+b,0)+x*y
    return {k:v for k,v in r.items() if v}
def pa(p,q,c=1):
    r=dict(p)
    for k,v in q.items(): r[k]=r.get(k,0)+c*v
    return {k:v for k,v in r.items() if v}
def mm(A,B): return [[pa(pm(A[i][0],B[0][j]),pm(A[i][1],B[1][j])) for j in (0,1)] for i in (0,1)]
def ms(A,B): return [[pa(A[i][j],B[i][j],-1) for j in (0,1)] for i in (0,1)]
O,Z={0:1},{}
def rT(k): return [[{k:1},{abs(k)-1-2*i:(1 if k>0 else -1) for i in range(abs(k))}],[Z,{-k:1}]]
rS=[[Z,{0:-1}],[O,Z]]; K0=[[{1:1,-1:-1},O],[O,{1:-1,-1:1}]]
im=lambda A,B:(A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
iv=lambda M:(M[3],-M[1],-M[2],M[0]); W=(0,1,1,0); T=(1,1,0,1); til=lambda g:im(im(W,g),W)
def rho(M):
    R=[[O,Z],[Z,O]]
    while M[2]:
        q=round(M[0]/M[2]) if abs(M[0])<2**50 else M[0]//M[2]
        R=mm(mm(R,rT(q)),rS); M=im((0,1,-1,0),im((1,-q,0,1),M))
    if M[0]<0: R=mm(mm(R,rS),rS); M=tuple(-x for x in M)
    return mm(R,rT(M[1]))
def g(a,s): y=pow(a,-1,s); return (a,(a*y-1)//s,s,y)
def data(A,B):
    g1=im(A,(1,1,-1,0)); h=im(iv(B),g1)                       # g1 = A (ST)^-1
    P=im(im(h,til(T)),iv(h)); Q=im(im(g1,til(im(im(iv(B),T),B))),iv(g1))
    return ms(mm(rho(g1),K0),rho(B)),P,Q
def test(A,B):
    X,P,Q=data(A,B); RT=rT(1)
    return X[1][0]=={}, mm(X,RT)==mm(RT,X), mm(X,rho(P))==mm(rho(Q),X)
if __name__=="__main__":
    # every coincidence with s < 120 found from scratch, with a-b in [-s, s]
    good=bad=wrong=0
    for s in range(3,120):
        F=[a for a in range(1,s) if gcd(a,s)==1]
        R={b:rho(g(b,s))[1][0] for b in F}
        for a in F:
            r=rho(g(a,s)); J=pa(pa(r[1][0],pm(r[1][1],{-1:1})),pm(r[1][1],{1:1}),-1)
            for b in F:
                for k in (-1,0,1):
                    # J(A) = u^-1 Sigma(T^k B), and Sigma(T^k B) = u^-k Sigma(B)
                    if pm(R[b],{-1-k:1})==J:
                        t=test(g(a,s),im((1,k,0,1),g(b,s))); good+=all(t); bad+=not all(t)
    print("coincidences below 120:",good+bad,"| the three equalities hold:",good,"| fail:",bad)
    n=0
    while n<300:
        s=random.randrange(5,120); a,b=random.randrange(1,s),random.randrange(1,s)
        if gcd(a,s)>1 or gcd(b,s)>1: continue
        t=test(g(a,s),g(b,s))
        if t[0]: continue
        n+=1; wrong+=t[1] or t[2]
    print("pairs that are not coincidences:",n,"| intertwined by accident:",wrong)
