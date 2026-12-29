"""Outils communs piste O. Importe d2form depuis ../C/d2formula.py (chemins relatifs)."""
import os, sys, math
HERE=os.path.dirname(os.path.abspath(__file__)); CDIR=os.path.join(HERE,'..','C')
sys.path.insert(0,CDIR)
_src=open(os.path.join(CDIR,'d2formula.py')).read().split("w=(1,9,11,2,2); E=Eof(w)")[0]
_src=_src.replace("sys.path.insert(0,'/tmp/agents/C')","sys.path.insert(0,%r)"%CDIR)
exec(_src)
from lib import Eof
def adm(E,m,e,N):
    p=(E[0]-1)*e+E[1]*N; q=E[2]*e+(E[3]-1)*N
    return math.gcd(e,N)==1 and p%m==0 and q%m==0 and math.gcd(p,q)==m
def act(M,e,N):
    a,b=M[0]*e+M[1]*N,M[2]*e+M[3]*N; k=math.gcd(a,b); a//=k;b//=k
    return (-a,-b) if b<0 or (b==0 and a<0) else (a,b)
def inv(E):
    d=E[0]*E[3]-E[1]*E[2]; return (E[3]*d,-E[1]*d,-E[2]*d,E[0]*d)
def Qf(E,e,N): return e*(E[2]*e+E[3]*N)-N*(E[0]*e+E[1]*N)   # det(f,Ef)
def canon(E,e,N):
    """representant de hauteur minimale max(|e|,N) dans l'orbite de E (E et E^-1)"""
    Ei=inv(E); best=(max(abs(e),N),N,e); 
    for M in (E,Ei):
        x=(e,N)
        while True:
            y=act(M,*x)
            h=(max(abs(y[0]),y[1]),y[1],y[0])
            if h<best: best=h; x=y
            else: break
    return (best[2],best[1])
