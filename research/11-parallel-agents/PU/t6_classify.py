from pumpcore import *
import random, collections
random.seed(11)
L=[tuple(map(int,l.split())) for l in open('../S2/small_1-9-11-2-2_100000000000.txt')]
rot=lambda w:[w[i:]+w[:i] for i in range(len(w))]
Vs=rot([1,1,10,1])
st=collections.Counter(); exs=[]
for (n,Y,dd) in random.sample(L,800):
    g=gamb(n,Y); u=cf(Y,n); s=Fr(rofg(g),m)
    R=Mw(u); D=det(R); gw=(R[0],R[1]*D,R[2],R[3]*D)   # matrice du mot (meme 1re colonne)
    for i in range(1,len(u)+1):
        for V in Vs:
            G1=mul(mul(Mw(u[:i]),Mw(V)),inv(Mw(u[:i])))
            if G2of(G1,Fr(rofg(gw),m)) is None: continue
            vals,G2,ng=seq(gw,G1,8)
            al,ex0=analyse(vals,G1)
            neutral=len(set(vals))==1
            st[(neutral, al==0, ex0, 'n<0' if ng else '')]+=1
            if not neutral and al==0 and ex0 and len(exs)<3: exs.append((u,i,V))
print('(neutre, derive nulle, partie expo nulle):',st)
print(exs)
