"""Bibliotheque autonome piste C : rho, M, v_c, D_c avec python-flint."""
from flint import fmpz_poly
from math import gcd
import os

class L:
    """Laurent poly u^s * p(u)"""
    __slots__=('s','p')
    def __init__(s,p,sh=0):
        if not isinstance(p,fmpz_poly): p=fmpz_poly(p)
        s.p=p; s.s=sh; s.norm()
    def norm(s):
        if s.p==0: s.s=0; return
        c=s.p.coeffs(); k=0
        while c[k]==0: k+=1
        if k: s.p=fmpz_poly(c[k:]); s.s+=k
    def __add__(a,b):
        if a.p==0: return b
        if b.p==0: return a
        m=min(a.s,b.s); x=fmpz_poly([0]*(a.s-m)+[1])*a.p if a.s>m else a.p
        y=fmpz_poly([0]*(b.s-m)+[1])*b.p if b.s>m else b.p
        return L(x+y,m)
    def __neg__(a): return L(-a.p,a.s)
    def __sub__(a,b): return a+(-b)
    def __mul__(a,b): return L(a.p*b.p,a.s+b.s)
    def iszero(a): return a.p==0
    def lo(a): return a.s
    def hi(a): return a.s+a.p.degree()
    def coeffs(a): return [int(x) for x in a.p.coeffs()]
    def ev(a,x):
        return sum(int(c)*x**(i+a.s) for i,c in enumerate(a.p.coeffs()))
    def __repr__(a): return "u^%d*(%s)"%(a.s,a.p)
    def mirror(a):
        c=a.coeffs(); return L(c[::-1],-a.hi())

ONE=L([1]); ZERO=L([0]); U=L([1],1); UI=L([1],-1); DEL=U-UI
def mm(A,B):
    return [[A[i][0]*B[0][j]+A[i][1]*B[1][j] for j in (0,1)] for i in (0,1)]
def mv(A,v): return [A[0][0]*v[0]+A[0][1]*v[1],A[1][0]*v[0]+A[1][1]*v[1]]
def det2(v,w): return v[0]*w[1]-v[1]*w[0]
S=[[ZERO,-ONE],[ONE,ZERO]]
def qint(k):
    # [k] = (u^k-u^-k)/(u-u^-1)
    if k==0: return ZERO
    sg=1
    if k<0: k=-k; sg=-1
    p=L([1 if i%2==0 else 0 for i in range(2*k-1)],-(k-1))
    return p if sg>0 else -p
def T(k): return [[L([1],k),qint(k)],[ZERO,L([1],-k)]]
def im(A,B): return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
def rho(g):
    R=[[ONE,ZERO],[ZERO,ONE]]
    while g[2]:
        q=g[0]//g[2]; R=mm(mm(R,T(q)),S); g=im((0,1,-1,0),im((1,-q,0,1),g))
    if g[0]<0:
        R=[[-x for x in r] for r in R]; g=tuple(-x for x in g)
    return mm(R,T(g[1]))
W=(0,1,1,0)
K0=[[DEL,ONE],[ONE,-DEL]]
def Eof(w):
    E=(1,0,0,1)
    for q in w: E=im(E,(q,1,1,0))
    return tuple(-t for t in E)
def Mof(E):
    h=im(E,W)
    R=mm(rho(h),K0); R[0][0]=R[0][0]-ONE; R[1][1]=R[1][1]-ONE
    return R
def gmat(e,N):
    """g in SL2Z with g.inf = e/N (N>=0)"""
    if N==0: return (e,0,0,e)
    if N==1: return (e,-1,1,0)
    y=pow(e%N,-1,N); return (e,(e*y-1)//N,N,y)
def vc(e,N): R=rho(gmat(e,N)); return [R[0][0],R[1][0]]
def cprime(E,m,e,N):
    a=(E[0]-1)*e+E[1]*N; b=E[2]*e+(E[3]-1)*N
    if a%m or b%m: return None
    a//=m;b//=m
    if gcd(a,b)!=1: return None
    if b<0 or (b==0 and a<0): a,b=-a,-b
    return a,b
def Dc(E,m,M,e,N):
    cp=cprime(E,m,e,N)
    if cp is None: return None,None
    v=vc(e,N); w=vc(*cp)
    return det2(mv(M,v),w),cp
def cf(e,N):
    out=[]
    while N:
        q=e//N; out.append(q); e,N=N,e-q*N
    return out
def readtsv(f):
    return [x.rstrip('\n').split('\t') for x in open(f) if not x.startswith('#')][1:]
BASE='/home/claude/golden-heart-theorem/research/10-first-seeds/'
