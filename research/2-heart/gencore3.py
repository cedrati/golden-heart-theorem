import sympy as sp
from fractions import Fraction as F
from gencore2 import LamC,par,T,u
def x2(e,N,Lc):
    a,g,b=[sp.limit(Lc[i],u,1) for i in (0,1,3)]; return F(e,N)+F(int(g),int(b)), (a,g,b)
for t,pts in [((85,52,6),[(1,3)]),((445,57,3),[(7,15),(13,15),(41,90),(79,90),(253,555)]),((395,58,4),[(13,20),(17,20),(51,80),(69,80),(217,340)])]:
    Lc=LamC(*t)
    for e,N in pts:
        y,abg=x2(e,N,Lc)
        D=(Lc*par(e,N)-par(y.numerator,y.denominator)*Lc).applyfunc(lambda z:sp.factor(sp.simplify(z)))
        print(t,'Lambda(1)=',abg,'P_%d/%d -> P_%s :'%(e,N,y), D==sp.zeros(2,2),flush=True)
