import sympy as sp
from seedwords import rho,seedmat,K0,u,d,U_,S
g1,g2=seedmat(6,2,-5,1); X6=(rho(g1)*K0-rho(g2)).applyfunc(sp.factor)
Xp=u**3; N6=1+d**2
L3=sp.Matrix([[u*(Xp-N6/Xp)/d,(Xp/u**2-u**2/Xp)/d],[0,(N6*Xp-1/Xp)/d/u]])
print('X6/L3 :',[sp.factor(sp.cancel(X6[i]/L3[i])) for i in (0,1,3)])
L=lambda n:U_(n).T
P=L(3)*U_(1)*L(-3); Pp=U_(1)*L(-3)*U_(1)*L(3)*U_(-1)
print('X6 P = P\' X6 :',(X6*P-Pp*X6).applyfunc(sp.simplify)==sp.zeros(2,2),' X6 T = T X6:',(X6*U_(1)-U_(1)*X6).applyfunc(sp.simplify)==sp.zeros(2,2))
# miroir : barre de L3
L3b=L3.subs(u,1/u)
print('X6 vs L3 barre :',[sp.factor(sp.cancel(X6[i]/L3b[i])) for i in (0,1,3)])
