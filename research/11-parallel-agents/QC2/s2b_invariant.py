"""S2b (tache A2) : description explicite des invariants mod 32 et mod 49.
(1) mod 32 : orbite fertile = orbite jumelle + 8(z+Y)^2, forme nulle mod 32 sur les vecteurs impairs (donc d2 mod 32 identique).
(2) mod 49 : r_g a son coefficient du milieu = 0 mod 49 et A, C = 0 mod 7 ; donc B mod 49 de Q_cl est invariant.
(3) affichage des orbites mod 32 et 49."""
from qc2lib import *
G=genset('A',101); GB=genset('B',202)
for M in (32,64,49):
    oj=orbitM(Qint('jum'),M,G)
    for k in FERT:
        of=orbitM(Qint(k),M,G)
        # translate of twin orbit by 8(z+Y)^2 = (8,16,8)?
        tr={((a+8)%M,(b+16)%M,(c+8)%M) for a,b,c in oj}
        print(M,k,'fert = jum + 8(z+Y)^2 :',tr==of)
# middle coefficient mod 49 of r_g on 300 elements, and A,C of r_g mod 7
import random
rng=random.Random(9); bad=0
for _ in range(300):
    g=rand_gamma2(rng,300,10000); r=[int(x) for x in r_H(g)]
    bad+= (r[1]%49!=0) or (r[0]%7!=0) or (r[2]%7!=0)
print('r_g : milieu = 0 mod 49 et A,C = 0 mod 7 : echecs',bad,'/ 300')
# values mod 32 of 8(z+Y)^2 on odd vectors
print('8(z+Y)^2 mod 32 sur z,Y impairs :', {(8*(z+Y)**2)%32 for z in range(1,64,2) for Y in range(1,64,2)}, '; mod 64 :', {(8*(z+Y)**2)%64 for z in range(1,64,2) for Y in range(1,64,2)})
print('B mod 49 de Q_cl :', {k:Qint(k)[1]%49 for k in DATA}, ' A,C mod 7 :', {k:(Qint(k)[0]%7,Qint(k)[2]%7) for k in DATA})
for M in (32,49):
  for k in ('jum','cous','tem','c1483'):
    o=sorted(orbitM(Qint(k),M,G)); print(M,k,tuple(x%M for x in Qint(k)), o[:49])
