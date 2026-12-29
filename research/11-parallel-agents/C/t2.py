import sys; sys.path.insert(0,'/tmp/agents/C')
from qlev import *
import sympy as sp
q=sp.symbols('q')
def qpoly(a):
    s,c=toq(a); k=(s-(s%2))//2
    return sp.expand(sum(int(x)*q**(j+k) for j,x in enumerate(c)))
for w,c in [((1,4,8,3,5),(6,5)),((1,9,11,2,2),None)]:
    E=Eof(w); Mp=Mprime(E); d=Mp[0][0]*Mp[1][1]-Mp[0][1]*Mp[1][0]
    dq=qpoly(d); print(w, sp.factor(dq))
    if c:
        V,p=Vq(*c); MV=mv(Mp,V)
        f=sp.factor_list(sp.numer(sp.together(dq)))[1]
        for fac,ex in f:
            if sp.degree(fac,q)<1: continue
            rts=sp.Poly(fac,q).nroots()
            vals=[max(abs(complex(sp.N(qpoly(MV[i]).subs(q,r)))) for i in (0,1)) for r in rts[:2]]
            print('  facteur',fac,'|MV| aux 2 premieres racines',vals)
