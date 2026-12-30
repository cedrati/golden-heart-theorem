from pulib import *
import random, collections
random.seed(7)
def Ts(s): return (1,s,0,1)
def mulF(A,B): return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
def G2of(G1,s):
    P=mulF(mulF(Ts(-s),inv(G1)),Ts(s)); assert all(Fr(x).denominator==1 for x in P); return tuple(int(x) for x in P)
L=[tuple(map(int,l.split())) for l in open('../S2/small_1-9-11-2-2_100000000000.txt')]
TW=key_nY(m,L[0][0],L[0][1])
def randU(M):
    gens=[(1,M,0,1),(1,0,M,1),(1,-M,0,1),(1,0,-M,1)]
    U=I
    for _ in range(random.randrange(1,4)): U=mul(U,random.choice(gens))
    return U
st=collections.Counter()
for (n,Y,dd) in random.sample(L,150):
    g=gamb(n,Y); r=rofg(g); s=Fr(r,m)
    U=randU(196); G1=mulF(mulF(Ts(s),U),Ts(-s)); G1=tuple(int(x) for x in G1)
    if abs(G1[0]+G1[3])<=2: continue
    G2=G2of(G1,s)
    vals=[]; gj=g
    for j in range(6):
        if gj[2]<0: gj=tuple(-x for x in gj)
        assert rofg(gj)==r or True
        vals.append(d2g(gj)); 
        X=EnY(gj[2],gj[0]); assert X is not None
        gj=mul(mul(G1,gj),G2)
    d1=[vals[i+1]-vals[i] for i in range(5)]
    st[('const' if len(set(vals))==1 else 'affine' if len(set(d1))==1 else 'general')]+=1
print(st)
