"""Variante : on ajoute les sommes de Dedekind classiques s(a,c), s(a,c)^2 et leurs produits par des monomes."""
from step4c import *
mons2=[(i,j,k) for i in range(3) for j in range(3) for k in range(-1,3) if 0<=i+j+k<=2]
def fe(a,b,c,d):
    s=ded(a,c)
    return [F(c**3)*s3(a,c), F(c**3)*s3(d,c), F(c**3)*s*s]+[F(a**i*d**j)*(F(c)**k) for i,j,k in mons]+[s*F(a**i*d**j)*(F(c)**k) for i,j,k in mons2]
import step4c; step4c.fe=fe
step4c.nm=['c^3 s3(a,c)','c^3 s3(d,c)','c^3 s^2']+['a^%d d^%d c^%d'%m for m in mons]+['s a^%d d^%d c^%d'%m for m in mons2]
for w in ['Sig','J']:
    try: step4c.run(w)
    except ValueError as ex: print(w,'incompatible')
