# Q2f : pour chaque classe, pompes neutres (insertion d'une rotation du bloc de la classe, bilaterale, d2 constant j<=3)
# sur les N premiers couples ; axes de X et G secants ou disjoints ; niveaux portes.
import sys,math,collections; sys.path.insert(0,'.')
from w2lib import *
sys.path.insert(0,'../PU'); from pumpcore import G2of, seq
from fractions import Fraction as Fr
from q2e_helpers import inter
cls={'1-9-11-2-2_100000000000':[(1,1,10,1)],'1-1-1-2-1-2-1-2-6_1000000000':[(7,1,2,1)],'1-4-8-3-5_1000000000':[(3,1,1,8)],
     '1-2-2-11-9_100000000000':[(1,1,10,1),(7,1,2,1)]}
N=int(sys.argv[1]) if len(sys.argv)>1 else 1500
for f,bl in cls.items():
    Vs=set(tuple(b[k:]+b[:k]) for b in bl for k in range(len(b)))
    L=[tuple(map(int,l.split())) for l in open('../S2/small_%s.txt'%f)]
    L=sorted(L)[:N]
    st=collections.Counter(); lev0=collections.Counter()
    for n,Y,dd in L:
        u=cf(Y,n); g=gamb(n,Y); r=rofg(g); X=EnY(n,Y); seen=set()
        for i in range(len(u)+1):
            for V in Vs:
                G=mul(mul(Mw(u[:i]),Mw(V)),inv(Mw(u[:i])))
                if G in seen or G2of(G,Fr(r,28)) is None: continue
                seen.add(G)
                vals,_,neg=seq(g,G,4)
                if neg or len(set(vals))>1: continue
                s=inter(X,G); st[s]+=1
                if dd==0: lev0[s]+=1
    print(f,'pompes neutres: secants',st[True],'disjoints',st[False],'| au niveau 0: secants',lev0[True],'disjoints',lev0[False])
