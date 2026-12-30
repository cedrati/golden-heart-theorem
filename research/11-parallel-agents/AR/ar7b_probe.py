"""AR7b : coefficients t^3 et t^2 de familles aleatoires [w ; t] (jumelles) : t^2 enorme devant t^3 = +-10, +-1590."""
import sys, random
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from ar4_fam import *
random.seed(5)
Q=CLASSES['twins'][2]
for _ in range(14):
    w=[random.randint(-10,10)]+[random.randint(1,6) for _ in range(random.randint(1,4))]
    (P,Qd),(P1,Q1)=conv(w)
    fam=family(Q,w,M=14,orbit=False)
    cs=set()
    for t0,poly,roots,n in fam:
        if poly is None: cs.add('FAIL'); continue
        pl=sp.Poly(poly,T).all_coeffs(); cs.add((pl[0], pl[1] if len(pl)>3 else None))
    d0 = d2_bhk(Q,P,Qd) if Qd>0 and admissible_zY(P,Qd) else None
    print(w,(P,Qd),'adm' if admissible_zY(P,Qd) else 'non-adm','gcd(P,14),gcd(Q,14)=',gcd(P,14),gcd(Qd,14),'d2(c0)=',d0,'coef t^3,t^2:',cs)
