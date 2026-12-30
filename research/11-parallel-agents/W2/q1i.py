# Q1i : parmi les 236 zeros du temoin (n<=1e9), combien portent une pompe neutre de trace 34 (bloc (7,1,2,1)),
# et combien sont le minimum (coeur) de l'orbite de cette pompe.
import sys,math; sys.path.insert(0,'.')
from w2lib import *
sys.path.insert(0,'../PU'); from pumpcore import G2of, seq
from fractions import Fraction as Fr
def pw(G,j):
    R=(1,0,0,1)
    for _ in range(abs(j)): R=mul(R,G if j>0 else inv(G))
    return R
Vs=set(tuple((7,1,2,1)[k:]+(7,1,2,1)[:k]) for k in range(4))
L=[tuple(map(int,l.split())) for l in open('../S2/small_1-1-1-2-1-2-1-2-6_1000000000.txt')]
Z=sorted((n,Y) for n,Y,d in L if d==0)
withp=0; core=0; cores=[]
for n,Y in Z:
    u=cf(Y,n); g=gamb(n,Y); r=rofg(g); X=EnY(n,Y); found=False; iscore=False
    for i in range(len(u)+1):
        for V in Vs:
            G=mul(mul(Mw(u[:i]),Mw(V)),inv(Mw(u[:i])))
            if G2of(G,Fr(r,28)) is None: continue
            vals,_,neg=seq(g,G,4)
            if neg or len(set(vals))>1: continue
            found=True
            p=pairX(conj(inv(G),X))
            if p and p[0]>n: iscore=True
    withp+=found; core+=iscore and found
    if found and iscore: cores.append(n)
print('zeros',len(Z),'avec pompe neutre (7,1,2,1):',withp,' dont coeur (n minimal) pour une de leurs pompes:',core, cores[:10])
