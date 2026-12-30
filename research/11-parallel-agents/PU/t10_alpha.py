# verifie : alpha = 2 m c(G1) (tr g2(G2) - tr g2(G1)) / (tr(G1)^2-4)   et  tr g2 fonction de classe
from pumpcore import *
from t9_coef import coefs
import random, collections
random.seed(4)
L=[tuple(map(int,l.split())) for l in open('../S2/small_1-9-11-2-2_100000000000.txt')]
rot=lambda w:[w[i:]+w[:i] for i in range(len(w))]
Vs=rot([1,1,10,1])
st=collections.Counter()
for (n,Y,dd) in random.sample(L,200):
    u=cf(Y,n); R=Mw(u); D=det(R); gw=(R[0],R[1]*D,R[2],R[3]*D); s=Fr(rofg(gw),m)
    cands=[]
    for i in range(1,len(u)+1):
        for V in Vs: cands.append(mul(mul(Mw(u[:i]),Mw(V)),inv(Mw(u[:i]))))
    U=I
    for _ in range(3): U=mul(U,random.choice([(1,196,0,1),(1,0,196,1),(1,-196,0,1),(1,0,-196,1)]))
    cands.append(tuple(int(x) for x in mulF(mulF(Ts(s),U),Ts(-s))))
    for G1 in cands:
        G2=G2of(G1,s)
        if G2 is None or abs(G1[0]+G1[3])<=2: continue
        vals,_,ng=seq(gw,G1,6); mu=(G1[0]+G1[3])**2-2
        a,u1,u2=coefs(vals,mu)
        pred=Fr(2*m*G1[2]*(trg2(G2)-trg2(G1)),(G1[0]+G1[3])**2-4)
        st[('alpha ok' if a==pred else 'alpha FAUX')]+=1
# classe : tr g2(h g h^-1) = tr g2(g)
bad=0
for _ in range(500):
    g=I;h=I
    for _ in range(6): g=mul(g,random.choice([(1,1,0,1),(1,-1,0,1),Sm]))
    for _ in range(6): h=mul(h,random.choice([(1,1,0,1),(1,-1,0,1),Sm]))
    bad+= trg2(mul(mul(h,g),inv(h)))!=trg2(g)
print(st,'classe: echecs',bad)
print('tr g2 des blocs:',{tuple(V):trg2(Mw(V)) for V in rot([1,1,10,1])+rot([7,1,2,1])+rot([3,1,1,8])})
