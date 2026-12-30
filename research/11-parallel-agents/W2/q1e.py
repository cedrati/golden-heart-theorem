import sys,math,itertools
sys.path.insert(0,'.')
from w2lib import *
sys.path.insert(0,'../PU'); from pumpcore import G2of
from fractions import Fraction as Fr
Vs=set()
for ell in (2,4,6):
    for v in itertools.product(range(1,13),repeat=ell):
        M=Mw(v)
        if M[0]+M[3]==34: Vs.add(v)
n,Y=130714949,None
for l in open('../S2/small_1-1-1-2-1-2-1-2-6_1000000000.txt'):
    a,b,d=map(int,l.split())
    if a==n: Y=b
u=cf(Y,n); print(n,Y,u)
X=EnY(n,Y)
for i in range(len(u)):
    for ell in (2,4,6):
        V=tuple(u[i:i+ell])
        if V not in Vs: continue
        G1=mul(mul(Mw(u[:i]),Mw(V)),inv(Mw(u[:i])))
        p=pairX(conj(inv(G1),X))
        if p and p[0]<n: print(' i',i,'V',V,'G1',G1,'->',p, 'd2',d2nY(*p) if math.gcd(*p)==1 else None)
# depuis 85 : X_j = G1^j X0 G1^-j
G1=None
G1=(38733, -10943, 136976, -38699)
for (n0,Y0) in [(85,24)]:
    X=EnY(n0,Y0)
    for j in range(-2,6):
        G=I_=(1,0,0,1)
        Gj=(1,0,0,1)
        for _ in range(abs(j)): Gj=mul(Gj,G1 if j>0 else inv(G1))
        p=pairX(conj(Gj,X)); print(' j',j,p, d2nY(*p) if p and math.gcd(*p)==1 and p[0]>1 else None)
print('G1 mod 28',[x%28 for x in G1],' G1 in Gamma0(28)?',G1[2]%28==0)
r=rofg(gamb(85,24)); print('G2of',G2of(G1,Fr(r,28)))
