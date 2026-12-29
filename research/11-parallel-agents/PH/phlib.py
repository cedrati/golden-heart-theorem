"""Piste PH : cumulants kappa_j en u=1 de Sigma(a/c) et J(a/c). Importe ../C (rho) et ../P (mk)."""
import os, sys
from fractions import Fraction as Fr
from math import gcd, comb
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE,'..','C')); sys.path.insert(0, os.path.join(HERE,'..','P'))
from lib import rho, ONE, DEL
from plib import mk
def polys(a,c):
    R=rho(mk(a,c)); Sg=R[1][0]; J=R[1][0]*ONE+R[1][1]*(-DEL)
    return Sg,J
def cumulants(f,jmax=6):
    cs=f.coeffs(); s=f.s
    m=[sum(Fr(p)*(s+i)**r for i,p in enumerate(cs)) for r in range(jmax+1)]
    mu=[x/m[0] for x in m]
    k=[Fr(0)]*(jmax+1)
    for r in range(1,jmax+1):
        k[r]=mu[r]-sum(comb(r-1,i-1)*k[i]*mu[r-i] for i in range(1,r))
    return k  # k[1]..k[jmax]
def kap(a,c,jmax=6):
    Sg,J=polys(a,c); return cumulants(Sg,jmax),cumulants(J,jmax),Sg.ev(1),J.ev(1)
# Bernoulli periodic
def Bb(j,x):
    x=x-(x.numerator//x.denominator)
    if j==1: return Fr(0) if x==0 else x-Fr(1,2)
    if j==2: return x*x-x+Fr(1,6)
    if j==3: return x**3-Fr(3,2)*x*x+x/2
    if j==4: return x**4-2*x**3+x*x-Fr(1,30)
    if j==5: return x**5-Fr(5,2)*x**4+Fr(5,3)*x**3-x/6
    if j==6: return x**6-3*x**5+Fr(5,2)*x**4-Fr(1,2)*x*x+Fr(1,42)
def Sjk(j,k,a,c):
    c=abs(c); return sum(Bb(j,Fr(i,c))*Bb(k,Fr(a*i,c)) for i in range(c))
def S13i(a,c):
    """S_{13}(a,c) exact via integers"""
    c=abs(c); tot=0
    for i in range(1,c):
        r=(a*i)%c
        if r==0: continue
        tot+=(2*i-c)*(2*r**3-3*r*r*c+r*c*c)
    return Fr(tot,4*c**4)
def S31i(a,c): return S13i(pow(a,-1,abs(c)),c)
def S22i(a,c):
    c=abs(c); tot=0
    for i in range(c):
        r=(a*i)%c
        tot+=(6*i*i-6*i*c+c*c)*(6*r*r-6*r*c+c*c)
    return Fr(tot,36*c**4)
def k3S(a,c): return 240*(S13i(a,c)-S31i(a,c))
def k3J(a,c): return 240*(S13i(a,c)+S31i(a,c))
