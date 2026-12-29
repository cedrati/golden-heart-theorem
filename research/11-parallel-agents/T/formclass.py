"""Classe (SL2(Z)) d'une forme quadratique binaire indefinie [a,b,c], disc non carre : representant canonique
= min du cycle de formes reduites (reduction de Gauss + operateur rho)."""
from math import isqrt
def _rho(a,b,c,D):
    # rho: (a,b,c) -> (c, -b + 2c t, ...) with t chosen so sqrt(D)-2|c| < b' < sqrt(D)
    s=isqrt(D); C=abs(c)
    # b' = -b mod 2C, in (s-2C, s]
    bp=(-b)%(2*C)
    # choose bp in range (s-2C, s]
    if C>s:
        # pick bp in (-C, C]
        if bp>C: bp-=2*C
    else:
        while bp<=s-2*C: bp+=2*C
        while bp>s: bp-=2*C
    return (c,bp,(bp*bp-D)//(4*c))
def isred(a,b,c,D):
    s=D**0.5
    return 0<b<s and s-b<2*abs(a)<s+b
def canon(a,b,c):
    D=b*b-4*a*c; f=(a,b,c)
    for _ in range(10000):
        if isred(*f,D): break
        f=_rho(*f,D)
    cyc=[f]; g=_rho(*f,D)
    while g!=f and len(cyc)<100000:
        cyc.append(g); g=_rho(*g,D)
    return min(cyc)
