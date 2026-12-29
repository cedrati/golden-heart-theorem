"""Crochet de Kauffman d'un entrelacs rationnel par recurrence de tangles (independant de rho).
Retourne la liste des coefficients, en q, de V(t = -q) normalise (unite et miroir retires : forme canonique)."""
from collections import defaultdict
def pmul(a,b):
    r=defaultdict(int)
    for i,x in a.items():
        for j,y in b.items(): r[i+j]+=x*y
    return {k:v for k,v in r.items() if v}
def padd(*ps):
    r=defaultdict(int)
    for p in ps:
        for k,v in p.items(): r[k]+=v
    return {k:v for k,v in r.items() if v}
A={1:1}; Ai={-1:1}; d={2:-1,-2:-1}; one={0:1}
def bracket(cf,vert=(-1,1)):
    f,g=one,{}
    x=({vert[0]:1}); y=({vert[1]:1})
    for i,a in enumerate(cf):
        for _ in range(a):
            if i%2==0:  # horizontal
                f,g=pmul(f,A), padd(pmul(f,Ai),pmul(g,A),pmul(pmul(g,Ai),d))
            else:       # vertical
                f,g=padd(pmul(f,pmul(x,d)),pmul(f,y),pmul(g,x)), pmul(g,y)
    return padd(pmul(f,d),g)
def canon_from_bracket(P):
    ks=sorted(P); k0=ks[0]
    assert all((k-k0)%4==0 for k in ks)
    # P = A^k0 * p(A^4) ; V(t) ~ p(t^-1) ; at t=-q -> p(-1/q) ; coefficients in q up to unit/reversal
    c=[0]*((ks[-1]-k0)//4+1)
    for k in ks: c[(k-k0)//4]=P[k]*(-1)**((k-k0)//4)
    if c[0]<0: c=[-x for x in c]
    return canon(c)
def canon(c):
    c=list(c)
    while c and c[0]==0: c.pop(0)
    while c and c[-1]==0: c.pop()
    if c[0]<0: c=[-x for x in c]
    r=c[::-1]
    return tuple(min(c,r))
def cf(p,q):
    out=[]
    while q: a=p//q; out.append(a); p,q=q,p-a*q
    return out
