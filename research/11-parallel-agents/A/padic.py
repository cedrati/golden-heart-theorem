exec(open('/tmp/agents/A/rou.py').read())
import random
def hensel_root(h,p,k,r0):
    r=pari.Mod(r0,p)
    for j in range(1,k+1):
        pass
    # use polrootspadic
    R=pari.polrootspadic(h,p,k)
    out=[]
    for t in R:
        t=int(pari.lift(pari.Mod(t,p**k))) if False else int(pari("(t,m)->lift(Mod(truncate(t),m))")(t,p**k))
        if (t-r0)%p==0: out.append(t)
    return out
def sqrt_mod(t,p,k,s0):
    # u^2=t mod p^k, u=s0 mod p
    u=s0
    for _ in range(k+2):
        u=(u-(u*u-t)*pow(2*u,-1,p**k))%p**k
    assert (u*u-t)%p**k==0
    return u
def vcmod(e,N,u,P):
    S=pari.matrix(2,2,[0,-1,1,0]); T=pari.matrix(2,2,[pari.Mod(u,P),1,0,pari.Mod(pow(u,-1,P),P)])
    S=S*pari.Mod(1,P)
    v=vc(e,N,S,T); return int(pari.lift(v[0])),int(pari.lift(v[1]))
def proj(v,P,p):
    a,b=v
    if b%p: return ('f',a*pow(b,-1,P)%P)
    return ('i',b*pow(a,-1,P)%P)
