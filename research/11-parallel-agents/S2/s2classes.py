"""Cle de classe (g, forme canonique) d'un mot (methode de F/f7_rank.py), forme A>0 du cycle, unite propre."""
import os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE,'..','T')); sys.path.insert(0, os.path.join(HERE,'..','K'))
from math import gcd, isqrt
from formclass import canon, _rho, isred
from tlib import triples, setup
import cypari2
pari=cypari2.Pari()
def key_nY(m,n,Y):
    t=-m*m-2; D=t*t-4*m*m
    bq=2*m*Y-t; c=(bq*bq-D)//(4*n); g=gcd(gcd(n,abs(bq)),abs(c))
    return (g,canon(n//g,bq//g,c//g))
def wordkey(w):
    E,m,M,h=setup(w); 
    for r in triples(w,12):
        n,A,B=abs(r['n']),r['A'],r['B']
        if n<=1: continue
        sig=(A[0]-B[0])//m; return m, key_nY(m,n,(sig*B[0])%n)
def posform(f):
    a,b,c=f; D=b*b-4*a*c
    g=f
    for _ in range(100000):
        if g[0]>0: return g
        g=_rho(*g,D)
    raise Exception('no A>0')
def unit(Dp):
    """(t,u) minimal t>0,u>0 avec t^2-Dp u^2=4 (unite propre fondamentale de l'ordre de disc Dp)"""
    e=pari.quadunit(Dp)  # x + y*w, w=(Dp%4 + sqrt(Dp))/2
    x=int(pari.real(e)); y=int(pari.imag(e))
    r=Dp%4  # w=(r+sqrt)/2 -> e=(2x+ry + y sqrt)/2
    t,u=2*x+r*y,y
    nm=(t*t-Dp*u*u)//4
    if nm==-1: t,u=(t*t+Dp*u*u)//2, t*u   # carre
    if t<0: t,u=-t,-u
    if u<0: u=-u   # (t,u) et (t,-u) : on veut u>0 (M ou M^-1)
    assert t*t-Dp*u*u==4
    return t,u
def setupword(w):
    m,(g,f)=wordkey(w); t=-m*m-2
    A,B,C=posform(f); Dp=B*B-4*A*C; tu,uu=unit(Dp)
    return dict(m=m,t=t,g=g,form=(A,B,C),canon=f,Dp=Dp,tu=tu,uu=uu)
if __name__=='__main__':
    for s in sys.argv[1:]:
        w=tuple(int(a) for a in s.split(','))
        print(w, setupword(w))
