exec(open('/tmp/agents/A/which.py').read().split("if __name__")[0])
from math import gcd
def ring(m):
    # returns u as pari element; m=1 -> u=1, m=2 -> u=-1
    if m==1: return pari(1)
    if m==2: return pari(-1)
    return pari.Mod(pari('x'),pari.polcyclo(m,'x'))
def mats(u):
    S=pari.matrix(2,2,[0,-1,1,0]); T=pari.matrix(2,2,[u,1,0,1/u]); return S,T
def rhog(g,S,T):
    a,b,c,d=g; R=pari.matrix(2,2,[1,0,0,1])
    Si=-S
    while c!=0:
        k=a//c; R=R*(T**k); a,b=a-k*c,b-k*d
        R=R*S; a,b,c,d=c,d,-a,-b
    # now g=(a b;0 d), a=d=+-1
    if a==-1: R=-R; a,b,d=1,-b,1
    R=R*(T**b); return R
def vc(e,N,S,T):
    R=rhog(gmat(e,N),S,T); return (R[0,0],R[1,0])
def evlaur(d,u):
    return sum((pari(c)*u**k for k,c in d.items()),pari(0))
def Mat_at(E,u):
    M=Mq(E); return [[evlaur(M[i][j],u) for j in (0,1)] for i in (0,1)]
def xbar_at(h,u):  # h pari poly in q; x(u)=h(u^2)
    return pari.subst(pari.lift(h) if False else h,'q',u**2)
def cands(E,m,NM):
    out=[]
    for N in range(0,NM+1):
        for e in ([1] if N==0 else range(-3*N,3*N+1)):
            if gcd(e,N)!=1: continue
            a=(E[0]-1)*e+E[1]*N; b=E[2]*e+(E[3]-1)*N
            if a%m or b%m or gcd(a,b)!=m: continue
            a//=m;b//=m
            if b<0: a,b=-a,-b
            out.append(((e,N),(a,b)))
    return out
def unitratio(X,Y,u,mm):
    # is X = eps*Y with eps in +-u^k ? X,Y vectors
    for k in range(2*max(mm,1)):
        for s in (1,-1):
            ep=s*u**k
            if all(X[i]==ep*Y[i] for i in (0,1)): return (s,k)
    return None
