# Q1b : depuis chaque zero, inserer un bloc V (rotations de (7,1,2,1), et tout mot pair de longueur<=6 de trace 34)
# a chaque position i : G1 = M_H M_V M_H^-1, X1 = G1 X G1^-1 ; bilaterale ? d2 = 0 ?
import collections,sys,math,itertools
sys.path.insert(0,'../PU'); sys.path.insert(0,'../S2')
from pumpcore import *
f=sys.argv[1] if len(sys.argv)>1 else '1-1-1-2-1-2-1-2-6_1000000000'
L=[tuple(map(int,l.split())) for l in open('../S2/small_%s.txt'%f)]
Zset=set((n,Y) for n,Y,d in L if d==0)
Z=sorted(Zset)
rot=lambda w:[tuple(w[i:]+w[:i]) for i in range(len(w))]
Vs=set()
for ell in (2,4,6):
    for v in itertools.product(range(1,13),repeat=ell):
        M=Mw(v)
        if M[0]+M[3]==34: Vs.add(v)
print('blocs pairs de trace 34, longueur<=6 :',len(Vs), sorted(Vs,key=len)[:12])
res=collections.Counter(); ex=[]
for (n,Y) in Z[:60]:
    u=cf(Y,n); X=EnY(n,Y)
    for i in range(len(u)+1):
        for V in Vs:
            G1=mul(mul(Mw(u[:i]),Mw(V)),inv(Mw(u[:i])))
            p=pairX(conj(G1,X))
            if p is None: continue
            n1,Y1=p
            if n1<2 or math.gcd(n1,Y1)!=1: continue
            two=G2of(G1,Fr(rofg(gamb(n,Y)),m)) is not None
            dd=d2(n1,Y1)
            res[(two,dd==0,V)]+=1
            if dd==0 and len(ex)<30: ex.append((n,i,V,n1,Y1,two,(n1,Y1) in Zset))
for k,v in sorted(res.items(),key=lambda x:-x[1])[:30]: print(k,v)
for e in ex: print(e)
