# Q1c : reduction des zeros du temoin a des coeurs par pompes neutres inverses (blocs de trace 34 presents dans cf),
# et, pour chaque zero, existence d'une pompe neutre sortante (insertion) de trace 34.
import collections,sys,math,itertools
sys.path.insert(0,'../PU'); sys.path.insert(0,'../S2')
from pumpcore import *
f=sys.argv[1] if len(sys.argv)>1 else '1-1-1-2-1-2-1-2-6_1000000000'
L=[tuple(map(int,l.split())) for l in open('../S2/small_%s.txt'%f)]
Z=sorted((n,Y) for n,Y,d in L if d==0); Zs=set(Z)
Vs=set()
for ell in (2,4,6):
    for v in itertools.product(range(1,13),repeat=ell):
        M=Mw(v)
        if M[0]+M[3]==34: Vs.add(v)
def reduce1(n,Y):
    u=cf(Y,n); best=None
    for i in range(len(u)):
        for ell in (2,4,6):
            V=tuple(u[i:i+ell])
            if V not in Vs: continue
            G1=mul(mul(Mw(u[:i]),Mw(V)),inv(Mw(u[:i])))
            p=pairX(conj(inv(G1),EnY(n,Y)))
            if p is None: continue
            n1,Y1=p
            if n1>=n or n1<2 or math.gcd(n1,Y1)!=1: continue
            if G2of(G1,Fr(rofg(gamb(n1,Y1)),m)) is None: continue
            if d2(n1,Y1)!=0: continue
            if best is None or n1<best[0]: best=(n1,Y1,V)
    return best
cores=collections.defaultdict(list); dep=collections.Counter()
for n,Y in Z:
    cur=(n,Y); k=0; path=[]
    while True:
        r=reduce1(*cur)
        if r is None: break
        path.append(r[2]); cur=r[:2]; k+=1
    dep[k]+=1; cores[cur].append((n,k))
print('zeros',len(Z),'profondeurs',sorted(dep.items()),'coeurs',len(cores))
for c,v in sorted(cores.items())[:15]: print(' coeur',c,cf(c[1],c[0]),'porte',v)
cnt=collections.Counter(len(str(c[0]))-1 for c in cores); print('coeurs par decade',sorted(cnt.items()))
