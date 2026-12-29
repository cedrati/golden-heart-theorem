"""Etape 2 : J(gamma) (colonne (a,s)) = +- u^k V_K(t=-q^{+-1}), q=u^2, K = noeud rationnel s/(-a).
Comparaison exacte avec le crochet de Kauffman calcule independamment (jones.py)."""
from klib import *
from jones import *
from math import gcd
def Jq(g):
    P=Jw(g); c=P.coeffs(); lo=P.lo()
    # J is in u; odd/even exponents -> extract q-coefficients
    ex=[lo+i for i,x in enumerate(c) if x]
    assert all((x-ex[0])%2==0 for x in ex)
    return canon([c[i] for i in range(0,len(c),2)] if all(c[i]==0 for i in range(1,len(c),2)) else [c[i] for i in range(1,len(c),2)])
res={}
for vert in [(-1,1),(1,-1)]:
    ok=0; tot=0
    for s in range(2,40):
        for a0 in range(1,s):
            if gcd(a0,s)!=1: continue
            a=-a0  # knot s/(-a) = s/a0
            y=pow(a%s,-1,s); g=(a,(a*y-1)//s,s,y)
            tot+=1
            ok+= Jq(g)==canon_from_bracket(bracket(cf(s,a0),vert))
    res[vert]=(ok,tot)
print(res)
