import sympy as sp
from gencore import LamC,u,d,S,T
def U_(n): return sp.Matrix([[u**n,sp.cancel((u**n-u**-n)/d)],[0,u**-n]])
def L_(n): return U_(n).T
def par(e,N):   # rho de la parabolique fixant e/N : g T g^-1, g(inf)=e/N
    from lam import rho
    # g=(e,*;N,*)
    x,y=pow(e,-1,N) if N>1 else 0,0
    # e*dd - b*N = 1
    dd=pow(e,-1,N) if N>1 else 1; b=(e*dd-1)//N
    G=rho((e,b,N,dd)); return (G*T*G.inv()).applyfunc(sp.simplify)
L6=LamC(85,52,6)
for (e,N),(e2,N2) in [((1,3),(2,3))]:
    D=(L6*par(e,N)-par(e2,N2)*L6).applyfunc(lambda z:sp.factor(sp.simplify(z))); print('m6 entrelacement P_{1/3}->P_{2/3}:',D)
print('m6 commute T:',(L6*T-T*L6).applyfunc(sp.simplify))
for t,pts,k,m in [((445,57,3),[(7,15),(13,15),(41,90),(79,90)],-1,3),((395,58,4),[(13,20),(17,20),(51,80),(69,80)],-2,4)]:
    Lc=LamC(*t); print(t,'commute T:',(Lc*T-T*Lc).applyfunc(sp.simplify))
    from fractions import Fraction as F
    for e,N in pts:
        x2=F(e,N)+F(k,m); 
        D=(Lc*par(e,N)-par(x2.numerator%x2.denominator,x2.denominator)*Lc).applyfunc(lambda z:sp.factor(sp.simplify(z)))
        print('   P_%d/%d -> P_%s :'%(e,N,x2), D==sp.zeros(2,2))
