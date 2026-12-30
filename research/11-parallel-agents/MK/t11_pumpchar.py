# verification : pour toute solution G = alpha + (gamma/w) sigma, G pompe  <=>  gamma/((xi-1)/2) in b  (i.e. (delta)sigma entier)
import random, itertools
import mklib
from mklib import *
random.seed(11)
reps=[X_of_ideal(ideal_in_class(c)) for c in itertools.product(range(CYC[0]),range(CYC[1]))]
half=(Fr(-393,2),Fr(1,2))           # (xi-1)/2
tot=agree=0
for _ in range(300):
    y=random.choice([34,62,99,786,782,-34,10,6]); z=random.randint(-10**5,10**5)
    if (z-y)%2: z+=1
    g=gram(x0,y,z)
    if g==0: continue
    X=random.choice(reps); B=basis_of_X(X)
    S=realise(X,y,z,allsol=True); Sp=set(realise(X,y,z,pump=True,allsol=True))
    for G in S:
        # recuperer beta : G - mat(alpha) = mat(beta sigma)
        al=alpha_of(y,z); Ma=matphi(al,(Fr(0),Fr(0)),B); Mb=tuple(Fr(G[i])-Ma[i] for i in range(4))
        # beta tel que matphi(0,beta)=Mb : resoudre lineairement (2 inconnues)
        M1=matphi((Fr(0),Fr(0)),(Fr(1),Fr(0)),B); M2=matphi((Fr(0),Fr(0)),(Fr(0),Fr(1)),B)
        # Mb = p M1 + q M2
        import sympy
        p,q=sympy.symbols('p q'); sol=sympy.solve([p*M1[i]+q*M2[i]-Mb[i] for i in range(4)],[p,q],dict=True)[0]
        beta=(Fr(str(sol[p])),Fr(str(sol[q]))); gam=kmul(beta,(Fr(0),Fr(1)))
        assert knorm(gam)==-g
        delta=kmul(kmul(gam,kinv(half)),(Fr(0),Fr(1,DD)))   # delta/w : beta' = delta/w? non : on teste delta in b via (delta) sigma
        delta=kmul(gam,kinv(half))
        inb=isint(matphi((Fr(0),Fr(0)),delta,B))
        tot+=1; agree+= (inb==(G in Sp))
print('solutions',tot,'accord (pompe <=> gamma in ((xi-1)/2) b) :',agree)
