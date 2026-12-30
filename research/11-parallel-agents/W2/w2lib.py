"""W2 : outils en espace des c (vecteurs f=(e,N)) <-> couples (n,Y) de S2/CP."""
import os,sys,math
HERE=os.path.dirname(os.path.abspath(__file__))
for d in ('PU','S2','C'): sys.path.insert(0,os.path.join(HERE,'..',d))
from pulib import mul,det,inv,Mw,cf,EnY,pairX,d2 as d2nY,gamb,rofg,conj,m
from s2classes import key_nY
WIT=(1,1,1,2,1,2,1,2,6); TW=(1,9,11,2,2)
def Eof(w): return tuple(-x for x in Mw(w))
def adm(E,e,N):
    p=(E[0]-1)*e+E[1]*N; q=E[2]*e+(E[3]-1)*N
    return math.gcd(e,N)==1 and p%m==0 and q%m==0 and math.gcd(p,q)==m
def partner(E,f):
    e,N=f; return (((E[0]-1)*e+E[1]*N)//m, (E[2]*e+(E[3]-1)*N)//m)
def c2nY(E,f):
    """(n,Y) du point admissible f : F'=(E-I)f/m, n=det(F',f), f = Y F' (mod n)"""
    Fp=partner(E,f); n=Fp[0]*f[1]-Fp[1]*f[0]
    an=abs(n)
    # Y : f - Y F' = 0 mod n ; resoudre sur une coordonnee inversible
    for lam in range(0,200):
        a=Fp[0]+lam*Fp[1]
        if math.gcd(a,an)==1:
            Y=(f[0]+lam*f[1])*pow(a,-1,an)%an; break
    else: raise ValueError
    assert all((f[j]-Y*Fp[j])%an==0 for j in (0,1))
    return n,Y
def d2c(E,f):
    n,Y=c2nY(E,f); return d2nY(abs(n),Y)
