# Tache 1 : relation de Fricke pour det X = -1, det G = 1 ; verification aleatoire
import random
from mklib import *
random.seed(1)
def rnd(dt):
    while True:
        a,b,c=[random.randint(-50,50) for _ in range(3)]
        if a==0: continue
        if (b*c+dt)%a==0: return (a,b,c,(b*c+dt)//a)
ok=0
for _ in range(20000):
    X=rnd(-1); G=rnd(1)
    x,y,z=tr(X),tr(G),tr(mul(X,G))
    k=tr(mul(mul(X,G),mul(inv(X),inv(G))))
    assert k==-x*x+y*y-z*z+x*y*z-2
    # Gram (W2) = ((x^2+4)(y^2-4)-(2z-xy)^2)/16 = (k-2)/4 ; ici verifie la version 4(k-2)
    assert (x*x+4)*(y*y-4)-(2*z-x*y)**2==4*(k-2)
    # discriminant (det de la forme trace) de l'ordre Z<1,X,G,XG>
    E=[(1,0,0,1),X,G,mul(X,G)]
    T=[[tr(mul(a,b)) for b in E] for a in E]
    import sympy
    if _<300:
        dd=sympy.Matrix(T).det(); assert dd==-(k-2)**2, (dd,k)
    ok+=1
print('Fricke det(-1,1) : tr[X,G] = -x^2+y^2-z^2+xyz-2 ; 4(k-2)=(x^2+4)(y^2-4)-(2z-xy)^2 ; disc(Z<X,G>) = -(k-2)^2 :',ok,'tests OK')
print('W2 temoin :',kappa(-784,34,44),gram(-784,34,44),' jumelles :',kappa(-784,34,-44),gram(-784,34,-44))
