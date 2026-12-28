import sympy as sp
from lam import rho,gam,u,d
S=sp.Matrix([[0,-1],[1,0]]); K0=sp.Matrix([[d,1],[1,-d]]); T=sp.Matrix([[u,1],[0,1/u]])
def LamC(s,a,m):
    A=rho(gam(a,s)); B=rho(gam((a-m)%s,s))
    CJ=S*A*T.inv()*S.inv(); CK=S*B
    return (S.inv()*(CJ*K0-CK)).applyfunc(lambda e:sp.factor(sp.simplify(e)))
X=u**3; N6=1+d**2
L3=sp.Matrix([[u*(X-N6/X)/d,(X/u**2-u**2/X)/d],[0,(N6*X-1/X)/d/u]]).applyfunc(sp.factor)
for t in [(19,7,3),(85,52,6),(445,57,3),(395,58,4)]:
    Lc=LamC(*t); print(t,'Lambda_C =',Lc)
    if t[2] in (3,6): print('   ratio a Lambda_3 :',[sp.factor(sp.simplify(Lc[i]/L3[i])) if L3[i]!=0 else Lc[i] for i in range(4)])
