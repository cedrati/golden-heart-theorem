"""Piste PU : neutralite des blocs. Bibliotheque exacte (entiers)."""
import os,sys
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(HERE,'..','S2'))
from s2lib import d2num, F2
from s2classes import key_nY
m=28; t=-m*m-2
def mul(A,B): return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
def det(A): return A[0]*A[3]-A[1]*A[2]
def inv(A):
    d=det(A); assert d in (1,-1); return (d*A[3],-d*A[1],-d*A[2],d*A[0])
I=(1,0,0,1)
def Mw(w):
    R=I
    for a in w: R=mul(R,(a,1,1,0))
    return R
def cf(a,b):
    out=[]
    while b:
        q=a//b; out.append(q); a,b=b,a-q*b
    return out
def fromcf(w):
    R=Mw(w); return R[0],R[2]          # (Y,n)
def EnY(n,Y):
    R=m*Y*Y-t*Y+m
    if R%n: return None
    return (t+1-m*Y,R//n,-m*n,m*Y+1)
def pairX(X):
    """(n,Y) d'une matrice admissible X ; None si X n'est pas de la forme E_{n,Y}"""
    if X[2]%m or (X[3]-1)%m or X[0]+X[3]!=t+2 or det(X)!=-1: return None
    n=-X[2]//m; Y=(X[3]-1)//m
    if n<0: n=-n    # f -> Ef : (n,Y) -> (-n,Y)   (CP Prop 4d)
    return n,Y%n
def d2(n,Y):
    z,R=d2num(n,Y%n,m); assert R%(6*n*n)==0; return R//(6*n*n)
def inG0(G): return G[2]%m==0
def conj(G,X): return mul(mul(G,X),inv(G))
from fractions import Fraction as Fr
def F1(g):
    G0,G1_=F2(g); return Fr(G1_,2)
def gamb(n,Y):
    Y%=n; d=pow(Y,-1,n); return (Y,(Y*d-1)//n,n,d)
def rofg(g):
    Y,b,n,d=g; num=m*(Y+d+m)+2; assert num%n==0; return num//n
def d2g(g,r=None):
    """d2 = F1(g) - F1(g_a) + r - 2n,  g_a = (g + (m r;0 m)) J  (formule PU), n>0"""
    Y,b,n,d=g
    if r is None: r=rofg(g)
    ga=(Y+m,-(b+r),n,-(d+m))
    return F1(g)-F1(ga)+r-2*n
Sm=(0,-1,1,0)
def gam2(g):
    """gamma_2(g) = [F(g) | F(gS)] (matrice 2x2 rationnelle)"""
    a0,a1=F2(g); b0,b1=F2(mul(g,Sm)); return (Fr(a0,2),Fr(b0,2),Fr(a1,2),Fr(b1,2))
def trg2(g): G=gam2(g); return G[0]+G[3]
