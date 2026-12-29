"""Cusps of the Farey strip of the axis of E (vertices of Farey triangles crossed by the
geodesic xi- -> xi+), one period modulo E.  Exact comparisons via sympy-free integer test."""
import math, sys
sys.path.insert(0,'../C')
from lib import Eof, cf
def mul(A,B): return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
def inv(A):
    d=A[0]*A[3]-A[1]*A[2]; return (A[3]*d,-A[1]*d,-A[2]*d,A[0]*d)  # d=+-1
class Fix:
    """fixed points of E: roots of c x^2+(d-a)x-b=0 ; represented exactly"""
    def __init__(s,E):
        a,b,c,d=E; s.A=c; s.B=d-a; s.C=-b; s.disc=s.B*s.B-4*s.A*s.C
        assert s.disc>0 and math.isqrt(s.disc)**2!=s.disc
    def sign_g_inv_minus(s,g,r,sgn):
        """sign of (g^{-1} xi) - r for xi = root with sqrt sign sgn; computed exactly"""
        # xi=(-B+sgn sqrt(D))/(2A). g^{-1} xi = (a' xi+b')/(c' xi+d')
        gi=inv(g); a_,b_,c_,d_=gi
        # compare (a' xi + b') - r (c' xi + d') with sign of (c' xi + d'), r=p/q
        p,q=r
        X=(q*a_-p*c_, q*b_-p*d_)   # numerator*q:  X0 xi + X1
        Y=(c_,d_)
        return s._sgn(X)*s._sgn(Y)*(1 if q>0 else -1)
    def _sgn(s,X):
        # sign of X0*xi+X1, xi=(-B+t sqrt D)/(2A); multiply by 2A: X0(-B)+2A X1 + X0 t sqrt D
        u=-X[0]*s.B+2*s.A*X[1]; v=X[0]*s.t
        sg=1 if s.A>0 else -1
        return sg*sgnsum(u,v,s.disc)
def sgnsum(u,v,D):
    # sign of u + v sqrt(D)
    if v==0: return (u>0)-(u<0)
    if u==0: return (v>0)-(v<0)
    if (u>0)==(v>0): return 1 if u>0 else -1
    a=u*u; b=v*v*D
    return (1 if u>0 else -1) if a>b else (1 if v>0 else -1)
def strip(E, nper=1):
    F=Fix(E)
    def sg(g,r,t): F.t=t; return F.sign_g_inv_minus(g,r,t)
    # attracting fixed point of E^2: find which root; walk toward t=+1 root arbitrarily
    tp,tm=1,-1
    # find starting edge g with g^{-1}xi+ and g^{-1}xi- of opposite signs (edge inf,0)
    # use convergents of xi+
    F.t=tp
    # numeric xi values
    xp=(-F.B+math.sqrt(F.disc))/(2*F.A); xm=(-F.B-math.sqrt(F.disc))/(2*F.A)
    # build start: edge (n, n+1)-type from cf of xp until edge separates
    g=(1,0,0,1)
    for it in range(200):
        s1=sg(g,(0,1),tp); s2=sg(g,(0,1),tm)
        if s1!=s2: break
        # move g toward xi+: triangle side
        # current edge (g inf, g 0); go into triangle containing xi+ : third vertex g(1) if g^{-1}xi+>0 else g(-1)
        if s1>0:
            g = mul(g,(1,1,0,1)) if sg(g,(1,1),tp)>0 else mul(g,(1,0,1,1))
        else:
            g = mul(g,(1,-1,0,1)) if sg(g,(-1,1),tp)<0 else mul(g,(1,0,-1,1))
    else: raise Exception('no start')
    start=g; verts=[]; edges=[]
    def cusp(g,x):  # g.(x) x=(p,q)
        a,b=g[0]*x[0]+g[1]*x[1], g[2]*x[0]+g[3]*x[1]
        if b<0 or (b==0 and a<0): a,b=-a,-b
        return (a,b)
    def edgekey(g): return frozenset([cusp(g,(1,0)),cusp(g,(0,1))])
    target=edgekey(mul(E,start)); target2=edgekey(mul(inv(E),start))
    nsteps=0; found=0
    while True:
        k=edgekey(g); edges.append(k)
        for v in k:
            if v not in verts: verts.append(v)
        if nsteps>0 and k in (target,target2): break
        s1=sg(g,(0,1),tp)  # sign of g^{-1}xi+ (vs 0)
        if s1>0:
            g = mul(g,(1,1,0,1)) if sg(g,(1,1),tp)>0 else mul(g,(1,0,1,1))
        else:
            g = mul(g,(1,-1,0,1)) if sg(g,(-1,1),tp)<0 else mul(g,(1,0,-1,1))
        nsteps+=1
        if nsteps>20000: raise Exception('no period')
    return verts, edges, start
if __name__=='__main__':
    w=tuple(map(int,sys.argv[1].split(',')))
    E=Eof(w); v,e,_=strip(E)
    print(E,len(v),len(e)); print(v)
