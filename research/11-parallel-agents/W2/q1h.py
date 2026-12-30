# Q1h : orbite de (85,24) sous le groupe engendre par les deux pompes G_a, G_b (conjugaison X -> G X G^-1), n <= 1e9.
import sys,math,collections; sys.path.insert(0,'.')
from w2lib import *
Ga=(121,-47,224,-87); Gb=(38733,-10943,136976,-38699)
gens=[Ga,inv(Ga),Gb,inv(Gb)]
L=[tuple(map(int,l.split())) for l in open('../S2/small_1-1-1-2-1-2-1-2-6_1000000000.txt')]
Z=set((n,Y) for n,Y,d in L if d==0)
start=EnY(85,24); seen={pairX(start):start}; fr=[start]; lev=collections.Counter()
while fr:
    nf=[]
    for X in fr:
        for G in gens:
            X1=conj(G,X); p=pairX(X1)
            if p is None or p[0]<2 or math.gcd(*p)!=1 or p[0]>10**12 or p in seen: continue
            seen[p]=X1; nf.append(X1)
    fr=nf
for p in seen: lev[d2nY(*p)//240]+=1
inZ=[p for p in seen if p in Z]; small=[p for p in seen if p[0]<=10**9]
print('points atteints (n<=1e12):',len(seen),' niveaux:',dict(lev))
print('dont n<=1e9:',len(small),' parmi eux zeros de S2:',len(inZ),'/',len(Z))
print(sorted(p[0] for p in small))
