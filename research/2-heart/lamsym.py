import sympy as sp
u,X=sp.symbols('u X'); d=u-1/u; N6=1+d**2
def U_(v): return sp.Matrix([[v,(v-1/v)/d],[0,1/v]])
def L_(v): return sp.Matrix([[v,0],[(v-1/v)/d,1/v]])
K0=sp.Matrix([[d,1],[1,-d]]); Si=sp.Matrix([[0,1],[-1,0]])
CJ=L_(X/u)*U_(u); CK=U_(X*u)
tau=(N6*X-1/X)/d; taub=(X-N6/X)/d; q=lambda v:(v-1/v)/d
Lam=sp.Matrix([[u*taub,q(X/u**2)],[0,tau/u]])
for j in range(-3,4):
    Nn=(Si*(CJ*K0-u**j*CK)).applyfunc(sp.factor)
    r=[sp.simplify(Nn[i]*Lam[0,0]-Lam[i]*Nn[0]) for i in range(4)] if Nn[0]!=0 else None
    print(j, r)
# intertwining: Lam rho(T_{1/p}) ~ rho(T_{(p-1)/p}) Lam
Tq=L_(X)*U_(u)*L_(1/X); g2=U_(u)*L_(1/X); Tq2=g2*U_(u)*g2.inv()
D=(Lam*Tq-Tq2*Lam).applyfunc(sp.factor); print('entrelacement parabolique',D)
print('commute T',(Lam*U_(u)-U_(u)*Lam).applyfunc(sp.factor))
v=L_(X)*sp.Matrix([1,0]); w=g2*sp.Matrix([1,0])   # v_{1/p}=L^p e1 ; v_{(p-1)/p}=U L^{-p} e1
z=Lam*v; print('base 1/p :',sp.factor(z[0]*w[1]-z[1]*w[0]))
print('det Lam',sp.factor(Lam.det()))
