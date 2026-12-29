"""Version generale de scan.py : n'importe quel mot w et m. Orbites dedupliquees (representant canonique
minimisant (max(|e|,N), N, e), N>0), tous c admissibles avec N<=X, |e|<=X.
Usage: python3 scan_gen.py "1 4 8 3 5" 28 X  -> gen_<mot>_<X>.pkl"""
import sys, math, pickle
from fastd2 import D2
sys.path.insert(0,'../C'); from lib import Eof
w=tuple(map(int,sys.argv[1].split())); m=int(sys.argv[2]); X=int(sys.argv[3])
E=Eof(w); dt=E[0]*E[3]-E[1]*E[2]; Ei=(E[3]*dt,-E[1]*dt,-E[2]*dt,E[0]*dt)
A=(E[0]-1,E[1],E[2],E[3]-1); d2=D2(E,m)
def act(M,e,N):
    a,b=M[0]*e+M[1]*N,M[2]*e+M[3]*N
    if b<0 or (b==0 and a<0): a,b=-a,-b
    return a,b
def key(c): return (max(abs(c[0]),c[1]),c[1],c[0])
def is_canon(e,N):
    k0=key((e,N))
    for M in (E,Ei):
        x=(e,N)
        for _ in range(4):
            x=act(M,*x)
            if key(x)<k0: return False
    return True
out=[]; nadm=0
for N in range(1,X+1):
    rs=[r for r in range(m) if (A[0]*r+A[1]*N)%m==0 and (A[2]*r+A[3]*N)%m==0]
    for r in rs:
        e0=-X+((r+X)%m)
        for e in range(e0,X+1,m):
            p=A[0]*e+A[1]*N; q=A[2]*e+A[3]*N
            if math.gcd(p,q)!=m or math.gcd(e,N)!=1: continue
            nadm+=1
            if not is_canon(e,N): continue
            out.append((abs(d2(e,N)),e,N))
pickle.dump(dict(w=w,m=m,E=E,X=X,nadm=nadm,orb=out),open('gen_%s_%d.pkl'%('-'.join(map(str,w)),X),'wb'))
from collections import Counter
g=0
for v,_,_ in out: g=math.gcd(g,v)
z=[(e,N) for v,e,N in out if v==0]
print(w,m,'E=',E,'admissibles',nadm,'orbites',len(out),'pgcd d2',g,'orbites d2=0:',len(z),z[:10])
c=Counter(v//g for v,_,_ in out if g) ; print('plus petites |d2|/pgcd:',sorted(c.items())[:12])
