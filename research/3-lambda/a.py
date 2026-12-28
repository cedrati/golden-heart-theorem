import sympy as sp
from math import gcd
u=sp.symbols('u'); d=u-1/u; N6=d**2+1
E=lambda M:M.applyfunc(sp.cancel)
rT=lambda k:sp.Matrix([[u**k,sp.cancel((u**k-u**-k)/d)],[0,u**-k]]); rS=sp.Matrix([[0,-1],[1,0]]); K0=sp.Matrix([[d,1],[1,-d]])
def cusp(a,n):  # g dans SL2 de 1re colonne (a,n), rho(g) ; via Euclide
    M=sp.eye(2); x,y=a,n; I=sp.eye(2)
    while y:
        q=x//y; M=E(M*rT(q)*rS); I=I*sp.Matrix([[1,q],[0,1]])*rS; x,y=y,-(x-q*y)
    if x<0: M=-M; I=-I
    assert I[0,0]==a and I[1,0]==n
    return I,M
def J(a,n): I,M=cusp(a,n); k=(0-(-I[1,1]//n)-1) ; 
def Jv(M): return sp.cancel(M[1,0]-d*M[1,1])
def par(a,n): I,M=cusp(a,n); return E(M*rT(1)*M.inv())
def nrm(P):
    P=sp.Poly(sp.expand(sp.cancel(P)*u**200),u); c=P.all_coeffs(); 
    while c and c[-1]==0:c.pop()
    return tuple(c) if c[0]>0 else tuple(-x for x in c)
if __name__=='__main__':
    for n in range(2,14):
        cl={}
        for a in range(1,n):
            if gcd(a,n)>1: continue
            t=sp.expand(sp.cancel((rT(1)*par(a,n)).trace())); I,M=cusp(a,n); j=nrm(Jv(M))
            f=sp.factor(sp.cancel((2-t)))
            jj=sp.cancel(Jv(M)*Jv(M).subs(u,1/u)); 
            cl.setdefault(sp.srepr(t),[]).append((a,sp.simplify((t-(u**2+u**-2))+jj)==0 or sp.simplify(t-2+jj)==0))
        print(n,[v for v in cl.values()])
