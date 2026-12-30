# Q3c : transport des pompes du temoin par les conjugateurs (cadre E) : P (Q G Q^-1) P^-1 ; denominateurs.
import sys,math; sys.path.insert(0,'.')
from w2lib import *
from fractions import Fraction as Fr
Ew=Eof(WIT); Et=Eof(TW)
# cadre E : il faut Q avec Q^-1 E_w Q = X_811 ; on prend la pompe dans le cadre E via un c admissible : f=(18,13) a (n,Y)=(811,438)
# construire Q = [F' | v] avec F'=(E-I)f/m et Q gamma e0 = f
f=(18,13); Fp=partner(Ew,f); n,Y=c2nY(Ew,f); g=gamb(abs(n),Y)
# Q e0 = F', Q (Y,n) = f -> Q e1 = (f - Y F')/n
v=((f[0]-Y*Fp[0])//n,(f[1]-Y*Fp[1])//n); Q=(Fp[0],v[0],Fp[1],v[1])
X=mul(mul(inv(Q),Ew),Q) if det(Q) in (1,-1) else None
print('n,Y',n,Y,'det Q',det(Q),'Q^-1 E Q =',X,' EnY =',EnY(abs(n),Y))
Ga=(121,-47,224,-87); Jm=(1,0,0,-1); Ga=mul(mul(Jm,Ga),Jm) if n<0 else Ga; GE=mul(mul(Q,Ga),inv(Q)); print('pompe G_a dans le cadre E :',GE,'tr(E G)=',(lambda A:A[0]+A[3])(mul(Ew,GE)))
v1,v2=(10,-1,4,7),(-6,-11,-25,21)
dens=set()
for x in range(-30,31):
    for y in range(-30,31):
        P=tuple(x*s+y*t for s,t in zip(v1,v2)); d=det(P)
        if d==0: continue
        A=mul(mul(P,GE),(P[3],-P[1],-P[2],P[0]))
        den=Fr(math.gcd(*A),abs(d)).denominator; dens.add(den)
        if den==1: print('INTEGRAL', P, d)
print('denominateurs de P G P^-1 (|x|,|y|<=30) : min',min(dens),' exemples',sorted(dens)[:10])
