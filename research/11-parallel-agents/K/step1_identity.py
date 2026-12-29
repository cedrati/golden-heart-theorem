"""Etape 1 : D_c(u) = Sigma(B) - u J(A), B = g_{c'}^{-1} g_c, A = g_{c'}^{-1} h g~_c S T (h = E W).
Verifie exactement (polynomes de Laurent) sur des c des jumelles et de classes fertiles."""
from klib import *
from math import isqrt
def setup(word):
    E=Eof(word); A=(E[0]-1,E[1],E[2],E[3]-1); m2=A[0]*A[3]-A[1]*A[2]; m=isqrt(m2); assert m*m==m2
    return E,m,Mof(E),im(E,W)
def AB(E,m,h,e,N):
    cp=cprime(E,m,e,N)
    if cp is None: return None
    gc=gmat(e,N); gp=gmat(*cp)
    B=im(inv(gp),gc); A=im(im(im(inv(gp),h),til(gc)),ST)
    return cp,A,B
def check(word,Nmax,lim=40):
    E,m,M,h=setup(word); n=0; bad=0; soils=0
    for N in range(1,Nmax+1):
        for e in range(-3*N,3*N+1):
            from math import gcd
            if gcd(e,N)!=1: continue
            r=AB(E,m,h,e,N)
            if r is None: continue
            cp,A,B=r
            D,_=Dc(E,m,M,e,N)
            R=Sig(B)-U*Jw(A)
            ok=(D.p==R.p and D.s==R.s)
            n+=1; bad+= (not ok); soils+= D.iszero()
            if n>=lim: return n,bad,soils
    return n,bad,soils
if __name__=='__main__':
    for w,Nm in [((1,9,11,2,2),60),((1,3,3),40),((1,2,2),40),((3,3,3),40),((1,1,7),40)]:
        print(w, 'n,desaccords,sols =', check(w,Nm,lim=200))
