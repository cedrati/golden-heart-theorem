# Etape 2 de LV : reduction a un coeur par pompes neutres inverses.
import collections, sys, math
from pumpcore import *
rot=lambda w:[w[i:]+w[:i] for i in range(len(w))]
f=sys.argv[1] if len(sys.argv)>1 else '1-9-11-2-2_100000000000'
blocks=[[1,1,10,1]] if len(sys.argv)<3 else [list(map(int,b.split(','))) for b in sys.argv[2:]]
Vs=[]
for b in blocks:
    for v in rot(b):
        if v not in Vs: Vs.append(v)
import os
ANY=os.environ.get('ANY')=='1'; ELL=[2,4,6,8,10] if ANY else [4]
L=[tuple(map(int,l.split())) for l in open('../S2/small_%s.txt'%f)]
KEY=key_nY(m,L[0][0],L[0][1])
def reduce1(n,Y,dd):
    u=cf(Y,n); best=None
    for i in range(0,len(u)):
     for ell in ELL:
        if i+ell>len(u): continue
        if ell==4 and not ANY and u[i:i+4] not in Vs: continue
        H=u[:i]; V=u[i:i+ell]
        G1=mul(mul(Mw(H),Mw(V)),inv(Mw(H)))
        X1=conj(inv(G1),EnY(n,Y)); p=pairX(X1)
        if p is None: continue
        n1,Y1=p
        if n1>=n or n1<2 or math.gcd(n1,Y1)!=1: continue
        g=gamb(n1,Y1); s=Fr(rofg(g),m)
        if G2of(G1,s) is None: continue   # pas une pompe bilaterale
        if d2(n1,Y1)!=dd: continue        # pas neutre
        if best is None or n1<best[0]: best=(n1,Y1)
    return best
cores=collections.defaultdict(set); depth=collections.Counter(); keybad=0
for n,Y,dd in L:
    k=0; cur=(n,Y)
    while True:
        r=reduce1(cur[0],cur[1],dd)
        if r is None: break
        cur=r; k+=1
    keybad+= key_nY(m,cur[0],cur[1])!=KEY
    cores[dd].add(cur); depth[k]+=1
print(f,'couples',len(L),'profondeurs',sorted(depth.items()),'cle hors classe',keybad)
nc=sum(len(v) for v in cores.values()); print('nombre de coeurs',nc,'niveaux',len(cores))
allc=sorted((c[0],dd) for dd,v in cores.items() for c in v)
print('plus grand n de coeur',allc[-1], ' n max des donnees', max(x[0] for x in L))
# |d2| contre taille du coeur
import statistics
byk=sorted(cores.items(),key=lambda x:abs(x[0]))
for dd,v in byk[:12]: print('  k=%d'%(dd//240),'coeurs:',len(v),'n des coeurs:',sorted(c[0] for c in v)[:8])
# croissance : min |d2| sur les coeurs de taille n dans [10^e,10^(e+1))
mins=collections.defaultdict(lambda:10**30)
for dd,v in cores.items():
    for c in v: e=len(str(c[0]))-1; mins[e]=min(mins[e],abs(dd)//240)
print('min |k| sur les coeurs par decade de n:',sorted(mins.items()))
cnt=collections.Counter(len(str(c[0]))-1 for dd,v in cores.items() for c in v)
print('nombre de coeurs par decade de n:',sorted(cnt.items()))
