"""Comme step4e mais avec les bons poids (c^3 kappa2 est de degre 5 : a=1 donne c^3(c^2-1)/3)."""
from step4c import *
from step4e import B2, S22
def fe(a,b,c,d):
    s=ded(a,c); S=S22(a,c); t=s3(a,c)
    return [F(c**5)*s*s, F(c**4)*s*s, F(c**3)*s*s, F(c**5)*S, F(c**4)*S, F(c**3)*S, F(c**2)*S, F(c)*S]+[F(c)**k for k in range(-1,6)]
import step4c; step4c.fe=fe; step4c.nm=['c^5 s^2','c^4 s^2','c^3 s^2','c^5 S22','c^4 S22','c^3 S22','c^2 S22','c S22']+['c^%d'%k for k in range(-1,6)]
for w in ['Sig','J']:
    try: step4c.run(w)
    except ValueError as ex: print(w,'incompatible')
