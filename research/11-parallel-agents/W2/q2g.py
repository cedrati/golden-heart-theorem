# Q2g : pompes neutres a axes disjoints des jumelles : tau, coeur (minimum de n sur l'orbite), niveau du coeur.
import sys,math,collections; sys.path.insert(0,'.')
from w2lib import *
sys.path.insert(0,'../PU'); from pumpcore import G2of, seq
from fractions import Fraction as Fr
from q2e_helpers import inter
def pw(G,j):
    R=(1,0,0,1)
    for _ in range(abs(j)): R=mul(R,G if j>0 else inv(G))
    return R
f=sys.argv[1]; bl=[tuple(map(int,b.split(','))) for b in sys.argv[2:]]
Vs=set(tuple(b[k:]+b[:k]) for b in bl for k in range(len(b)))
L=sorted(tuple(map(int,l.split())) for l in open('../S2/small_%s.txt'%f))[:1500]
cores=collections.defaultdict(set); taus=collections.Counter()
for n,Y,dd in L:
    u=cf(Y,n); g=gamb(n,Y); r=rofg(g); X=EnY(n,Y); seen=set()
    for i in range(len(u)+1):
        for V in Vs:
            G=mul(mul(Mw(u[:i]),Mw(V)),inv(Mw(u[:i])))
            if G in seen or G2of(G,Fr(r,28)) is None: continue
            seen.add(G)
            vals,_,neg=seq(g,G,4)
            if neg or len(set(vals))>1 or inter(X,G): continue
            tau=(lambda A:A[0]+A[3])(mul(X,G)); taus[tau]+=1
            best=(n,Y)
            for j in range(-12,13):
                p=pairX(conj(pw(G,j),X))
                if p and p[0]<best[0]: best=p
            cores[(best,d2nY(*best)//240)].add(tau)
print(f,'tau des pompes disjointes:',taus.most_common(8))
cs=sorted(cores.items())
print('coeurs (n,Y),niveau -> tau :',len(cs)); 
for c in cs[:15]: print('  ',c[0],cf(c[0][0][1],c[0][0][0]),sorted(c[1]))
print('min |niveau| sur ces coeurs:',min(abs(c[0][1]) for c in cs))
