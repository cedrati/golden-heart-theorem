from pumpcore import *
import random, collections
random.seed(11)
L=[tuple(map(int,l.split())) for l in open('../S2/small_1-9-11-2-2_100000000000.txt')]
rot=lambda w:[w[i:]+w[:i] for i in range(len(w))]
Vs=rot([1,1,10,1])
def dbl_ins(u,w,i,V):
    """w = u avec V insere en i et un bloc V' (rotation) insere en k>=i+? """
    if w[:i]+V!=w[:i+4] or len(w)!=len(u)+8: return None
    if w[:i]!=u[:i] or w[i:i+4]!=V: return None
    rest_u=u[i:]; rest_w=w[i+4:]
    for k in range(len(rest_u)+1):
        if rest_w[:k]==rest_u[:k] and rest_w[k+4:]==rest_u[k:] and rest_w[k:k+4] in Vs: return k
    return None
st=collections.Counter()
for (n,Y,dd) in random.sample(L,800):
    u=cf(Y,n); R=Mw(u); D=det(R); gw=(R[0],R[1]*D,R[2],R[3]*D); s=Fr(rofg(gw),m)
    for i in range(1,len(u)+1):
        for V in Vs:
            G1=mul(mul(Mw(u[:i]),Mw(V)),inv(Mw(u[:i])))
            if G2of(G1,s) is None: continue
            vals,G2,ng=seq(gw,G1,8)
            if ng: continue
            neutral=len(set(vals))==1
            g1=mul(mul(G1,gw),G2); w=cf(g1[0]%g1[2],g1[2])
            k=dbl_ins(u,w,i,V)
            st[(neutral, vals[1]==vals[0], 'double-insertion' if k is not None else 'autre mot')]+=1
print('(neutre j<=7, d2(1)=d2(0), forme du mot):',st)
