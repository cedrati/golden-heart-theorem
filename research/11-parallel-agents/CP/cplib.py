"""Agent CP : outils exacts pour H1/H2 (couples (n,Y) des c admissibles)."""
import os, sys
from math import gcd, isqrt
HERE=os.path.dirname(os.path.abspath(__file__))
for d in ('T','K','C'): sys.path.insert(0, os.path.join(HERE,'..',d))
from formclass import canon
def Eof(w):
    E=(1,0,0,1)
    for q in w:
        a,b,c,d=E; E=(a*q+b,a,c*q+d,c)
    return tuple(-x for x in E)
def data(w):
    E=Eof(w); a,b,c,d=E
    A=(a-1,b,c,d-1); m2=A[0]*A[3]-A[1]*A[2]; m=isqrt(m2); assert m*m==m2 and a*d-b*c==-1
    t=a+d-2
    return E,A,m,t
def mv(M,v): return (M[0]*v[0]+M[1]*v[1], M[2]*v[0]+M[3]*v[1])
def det(v,w): return v[0]*w[1]-v[1]*w[0]
def qE(E):           # q_E(v)=det(v,Ev) = [c, d-a, -b]
    a,b,c,d=E; return (c,d-a,-b)
def content(f): return gcd(gcd(abs(f[0]),abs(f[1])),abs(f[2]))
def key(f):
    g=content(f); return (g,canon(f[0]//g,f[1]//g,f[2]//g))
def admissible(A,m,f):
    """renvoie F'=Af/m si f primitif, Af = 0 mod m et Af/m primitif, sinon None"""
    if gcd(f[0],f[1])!=1: return None
    x,y=mv(A,f)
    if x%m or y%m: return None
    F=(x//m,y//m)
    if gcd(F[0],F[1])!=1: return None
    return F
def egcd(a,b):
    if b==0: return (a,1,0) if a>=0 else (-a,-1,0)
    g,x,y=egcd(b,a%b); return g,y,x-(a//b)*y
def nY(A,m,f,F):
    """n = det(F',f) (signe), Y mod |n| avec f = Y F' (mod n), h=(f-YF')/n"""
    n=det(F,f)
    g,u,v=egcd(F[0],F[1]); assert g==1
    Y=(u*f[0]+v*f[1])%abs(n)
    assert (f[0]-Y*F[0])%n==0 and (f[1]-Y*F[1])%n==0
    return n,Y
def phi(m,t,n,Y):
    R=m*Y*Y-t*Y+m; assert R%n==0
    return (-m*n, 2*m*Y-t, -R//n)
def phiT(m,t,n,Y):
    R=m*Y*Y-t*Y+m; assert (m*R)%n==0
    return (n, 2*m*Y-t, m*R//n)
