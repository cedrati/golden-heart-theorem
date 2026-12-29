"""Hauteur archimedienne H(c)=prod_sigma ||V_c(sigma q0)|| sur les racines de la moitie X qui tue M'V_c.
Condition necessaire (coincidence via X) : V_c(q0) = unite * k0, donc H(c)=H0."""
import sys,math; sys.path.insert(0,'/tmp/agents/C')
from qlev import *
import numpy as np
import sympy as sp
from cypari import pari
pari.allocatemem(10**9)
q=sp.symbols('q')
def qpoly(a):
    s,c=toq(a); k=(s-(s%2))//2
    return sp.expand(sum(int(x)*q**(j+k) for j,x in enumerate(c)))
def halves_of(E):
    Mp=Mprime(E); d=Mp[0][0]*Mp[1][1]-Mp[0][1]*Mp[1][0]
    dq=sp.numer(sp.together(qpoly(d)))
    f=[fac for fac,ex in sp.factor_list(dq)[1] if sp.degree(fac,q)>=1]
    return Mp,f
def kernel_gen(Mp,X):
    """X sympy irreducible poly; returns (roots array, H0, k0 values at roots) or None"""
    Xc=sp.Poly(X,q).all_coeffs()
    xs='+'.join('(%d)*x^%d'%(c,len(Xc)-1-i) for i,c in enumerate(Xc))
    bnf=pari('bnfinit(%s,1)'%xs)
    def topari(a):
        p=sp.expand(qpoly(a)*q**200)  # clear negative powers then multiply back by q^-200 = unit
        P=sp.Poly(p,q); cs=P.all_coeffs()
        s='+'.join('(%d)*x^%d'%(c,P.degree()-i) for i,c in enumerate(cs))
        return pari('Mod(%s,%s)*Mod(x,%s)^(-200)'%(s,xs,xs))
    k1=topari(-Mp[0][1]); k2=topari(Mp[0][0])
    if k1==0 and k2==0: k1=topari(-Mp[1][1]); k2=topari(Mp[1][0])
    nf=bnf
    I=pari.idealadd(nf,pari.idealhnf(nf,pari.lift(k1)),pari.idealhnf(nf,pari.lift(k2)))
    pr=pari.bnfisprincipal(bnf,I)
    if any(int(t)!=0 for t in pari.Vec(pr[0])): return 'non principal'
    gam=pari.nfbasistoalg(nf,pr[1])
    k0=(k1/gam,k2/gam)
    rts=np.roots([int(c) for c in Xc])
    def ev(z):
        pol=pari.lift(z); co=[complex(pari.polcoef(pol,i)) for i in range(int(pari.poldegree(pol))+1)] if pol!=0 else [0]
        # complex() of pari rational
        return np.polyval(co[::-1],rts)
    a=ev(k0[0]); b=ev(k0[1])
    logH0=float(np.sum(np.log(np.sqrt(abs(a)**2+abs(b)**2))))
    return rts,logH0
def logH(c,rts):
    e,N=c; g=gmat(e,N)
    out=0.0
    us=np.sqrt(rts.astype(complex))
    vals=[]
    for u in us:
        R=rhonum(g,u); A=R[0][0]; B=R[1][0]*u
        vals.append(math.log(math.hypot(abs(A),abs(B))))
    return sum(vals)
def rhonum(g,u):
    R=np.eye(2,dtype=complex); S_=np.array([[0,-1],[1,0]],dtype=complex); d=u-1/u
    def Tk(k): return np.array([[u**k,(u**k-u**-k)/d],[0,u**-k]])
    while g[2]:
        qq=g[0]//g[2]; R=R@Tk(qq)@S_; g=im((0,1,-1,0),im((1,-qq,0,1),g))
    if g[0]<0: R=-R; g=tuple(-x for x in g)
    return R@Tk(g[1])
