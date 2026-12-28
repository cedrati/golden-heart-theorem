# structure de la condition : rang des coefficients de Y=u^x dans la ligne du bas
import sympy as sp
u,X,Y=sp.symbols('u X Y'); d=u-1/u
def T(i,j,k): v=X**i*Y**j*u**k; return sp.Matrix([[v,(v-1/v)/d],[0,1/v]])
S=sp.Matrix([[0,-1],[1,0]]); Si=-S
# bord gauche de longueur paire : ... coeur Jones = T(-(x+p-1)) Si T(1) S T(-x) Si | bord droit commence en position impaire
A=T(-1,-1,1)*Si*T(0,0,1)*S*T(0,-1,0)*Si
B=T(0,-1,0)*Si*T(1,1,1)*S
# J = l.A.r1 , Sigma/u = l.B.r2/u  : r1=R1 w-, r2=R2 e1, R2 = E'-type partner (parite opposee)
A=A.applyfunc(sp.factor);B=B.applyfunc(sp.factor)
for nm,M in (('A',A),('B',B)):
    for k in (-2,-1,0,1,2):
        C=M.applyfunc(lambda e: sp.factor(sp.expand(sp.simplify(e*d*d)).coeff(Y,k)))
        if C!=sp.zeros(2,2): print(nm,'Y^',k,'rang',C.rank(),[sp.factor(e) for e in C])
