"""Familles de candidats : cf = prefixe du developpement d'un point fixe xi+- de E, puis <= K chiffres libres <= B.
Test rapide modulo un grand premier en 2 points u, puis exact."""
import sys,math,random,pickle; sys.path.insert(0,'/tmp/agents/C')
from lib import *
from semi2 import fixed,cfx
from fractions import Fraction as Fr
P=(1<<61)-1
US=[random.Random(11).randrange(2,P) for _ in range(2)]
def imod(A,B): return ((A[0]*B[0]+A[1]*B[2])%P,(A[0]*B[1]+A[1]*B[3])%P,(A[2]*B[0]+A[3]*B[2])%P,(A[2]*B[1]+A[3]*B[3])%P)
def rmod(M,v):
    vi=pow(v,P-2,P); di=pow((v-vi)%P,P-2,P); R=(1,0,0,1)
    def T(k): a,b=pow(v,k%(P-1),P),pow(vi,k%(P-1),P); return (a,(a-b)*di%P,0,b)
    while M[2]:
        q=M[0]//M[2]; R=imod(imod(R,T(q)),(0,P-1,1,0)); M=im((0,1,-1,0),im((1,-q,0,1),M))
    if M[0]<0: R=tuple(-x%P for x in R); M=tuple(-x for x in M)
    return imod(R,T(M[1]))
def Mmods(E):
    out=[]
    for v in US:
        R=rmod(im(E,W),v); d=(v-pow(v,P-2,P))%P
        out.append(((R[0]*d+R[1]-1)%P,(R[0]-R[1]*d)%P,(R[2]*d+R[3])%P,(R[2]-R[3]*d-1)%P))
    return out
def gm(e,N): return gmat(e,N)
def Dzero_mod(mats,c,cp):
    for v,M in zip(US,mats):
        A=rmod(gm(*c),v); B=rmod(gm(*cp),v)
        x=(M[0]*A[0]+M[1]*A[2])%P; y=(M[2]*A[0]+M[3]*A[2])%P
        if (x*B[2]-y*B[0])%P: return False
    return True
def cfval(L):
    x=Fr(L[-1])
    for a in L[-2::-1]: x=a+1/x
    return x
def family(E,depth,K,B):
    S=set()
    for x in fixed(E):
        L=cfx(x,depth)
        for j in range(1,len(L)+1):
            pre=L[:j]
            S.add(cfval(pre))
            tails=[[]]
            for k in range(K):
                tails=[t+[b] for t in tails for b in range(1,B+1)]
                for t in tails:
                    # replace last digit by smaller one, then append tail
                    for last in range(1,pre[-1]+1) if j>1 else [pre[-1]]:
                        S.add(cfval(pre[:-1]+[last]+t))
    return S
def test(w,depth,K,B):
    E=Eof(w); m=math.isqrt(-E[0]-E[3]); mats=Mmods(E)
    A=(E[0]-1,E[1],E[2],E[3]-1); adj=(A[3],-A[1],-A[2],A[0])
    n=0; hits=[]
    for s in family(E,depth,K,B):
        p,r=s.numerator,s.denominator
        cands=[(p,r)]
        a,b=adj[0]*p+adj[1]*r, adj[2]*p+adj[3]*r
        if a%m==0 and b%m==0:
            a//=m;b//=m
            if b<0 or (b==0 and a<0): a,b=-a,-b
            if b>0 and gcd(a,b)==1: cands.append((a,b))
        for e,N in cands:
            if N<=0: continue
            cp=cprime(E,m,e,N)
            if cp is None: continue
            n+=1
            if Dzero_mod(mats,(e,N),cp): hits.append((e,N))
    return n,hits
