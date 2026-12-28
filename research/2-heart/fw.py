# mot de l'arbre pour chaque famille F1..F9
from verif import *
from cls import *
from fractions import Fraction
def cont(c):
    P,q=1,0
    for t in reversed(c):P,q=t*P+q,P
    return P,q
def point(a,b,s,p):
    """t=(e,N) : h avec E=h E_p h^-1 (h de SL2), (E-1)... t=h^-1 e2 pour E=gamma_b'^-1 gamma_a W"""
    E=E_of(a,b,s); Ep=(1-p-p*p,2-p*p,p,p-1); sg=1
    # resoudre E h = h Ep ; h=(x,y;z,w) lineaire : h= X + Y... : h = E Z0 + Z0 Ep^-1.. on cherche petits
    from itertools import product
    # solutions = module de rang 2 ; reduction via points fixes : h envoie fix(Ep) sur fix(E). base entiere :
    import sympy as sp
    M=sp.Matrix([[E[0]-Ep[0],-Ep[2],E[1],0],[-Ep[1],E[0]-Ep[3],0,E[1]],[E[2],0,E[3]-Ep[0],-Ep[2]],[0,E[2],-Ep[1],E[3]-Ep[3]]])
    ns=M.nullspace(); ns=[v*sp.ilcm(*[t.q for t in v]) for v in ns]; ns=[v/sp.igcd(*v) for v in ns]
    # saturer
    a0,b0=[list(map(int,v)) for v in ns]
    sol=[]
    from math import gcd as G
    g=0
    for i in range(4):
        for j in range(i): g=G(g,a0[i]*b0[j]-a0[j]*b0[i])
    # recherche det=1 sur combinaisons (i a0+j b0)/g
    det=lambda v:v[0]*v[3]-v[1]*v[2]
    A2,B2,C2=det(a0),a0[0]*b0[3]+b0[0]*a0[3]-a0[1]*b0[2]-b0[1]*a0[2],det(b0)
    out=[]
    for i in range(-4000,4001):
        # C2 j^2+B2 i j +A2 i^2 = g^2
        if C2==0: continue
        d=(B2*i)**2-4*C2*(A2*i*i-g*g)
        if d<0: continue
        r=isqrt(d)
        if r*r!=d: continue
        for num in (-B2*i+r,-B2*i-r):
            if num%(2*C2)==0:
                j=num//(2*C2); v=[i*x+j*y for x,y in zip(a0,b0)]
                if all(x%g==0 for x in v): out.append(tuple(x//g for x in v))
    return out
def info(A,B,p):
    s,a=cont(A); t,b=cont(B); assert s==t
    m=a-b
    if m<0: a,b=s-a,s-b
    if abs(m)!=p: return ('m',m)
    hs=point(a,b,s,p); res=set()
    for h in hs:
        e,N=-h[1],h[0]           # h^-1 e2
        if N<0:e,N=-e,-N
        res.add((N,e))
    return sorted(res)[:3]
if __name__=='__main__':
    F={'F1':lambda n:([n,1,n,n],[n+2,n-1,n+1],n+1),'F2':lambda n:([n,n-2,1,n-2],[n-1,n+1,n-2],n-1),
    'F3':lambda p:([p,2,1,p+1,1,p-1],[p,p+3,2,1,p-1],p),
    'F4':lambda p:([p-1,1,1,p-3,1,p-1],[p,p-3,1,1,p],p),
    'F5':lambda p:([p-1,p,1,p-1,p-2,p+1],[p-1,p+2,p-2,p-1,p+1],p),
    'F6':lambda p:([p-1,p,1,p-1,p,p+1],[p-1,p,p+2,p-1,p+1],p),'F8':lambda p:([p-1,p+2,p-1,1,p-2,p+1],[p-1,p+1,p+2,p-2,p+1],p),
    'F9':lambda p:([p-1,p,1,1,p-3,1,p-2,p+1],[p-1,p+1,p-3,1,1,p-1,p+1],p)}
    for n,f in F.items():
        for p in (5,6,7):
            A,B,q=f(p); pts=info(A,B,q)
            if pts and pts[0]=='m': print(n,p,pts); continue
            T=tree(q,max([N for N,e in pts if N<10**5]+[1])); print(n,'p',q,[(N,e,T.get((e%N,N),'infini' if N==0 else '?')) for N,e in pts])
