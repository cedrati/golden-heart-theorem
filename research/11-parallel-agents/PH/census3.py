"""Recensement symetrique : paires (a,b) mod n avec |k3S(b)|=|k3J(a)| (equation de phase seule), puis test kappa2.
Entiers : X13(a)=4n^4 S13(a,n), I(x)=36 n^4 S22(x,n)."""
import numpy as np, sys, pickle
from math import gcd
from collections import defaultdict
NMAX=int(sys.argv[1])
res=[]
for n in range(3,NMAX+1):
    i=np.arange(n,dtype=np.int64)
    u=[x for x in range(1,n) if gcd(x,n)==1]
    B1=np.where(i==0,0,2*i-n); B3=2*i**3-3*i*i*n+i*n*n
    P=6*i*i-6*i*n+n*n
    X13={x:int(np.dot(B1,B3[(i*x)%n])) for x in u}
    I={x:int(np.dot(P,P[(i*x)%n])) for x in u}
    inv={x:pow(x,-1,n) for x in u}
    KS=defaultdict(list); 
    for b in u: KS[abs(X13[b]-X13[inv[b]])].append(b)
    tgt=12*n*(n*n-1)
    for a in u:
        kj=abs(X13[a]+X13[inv[a]])
        for b in KS.get(kj,[]):
            k2ok = (5*(I[b]-I[a])==tgt)   # d2=0 <=> I(b)-I(a)=12n(n^2-1)/5
            res.append((n,a,b,k2ok,kj==0))
pickle.dump(res,open('census3_%d.pkl'%NMAX,'wb'))
nontriv=[r for r in res if not r[4]]
print('paires k3-compatibles (k3!=0):',len(nontriv),' dont k2 aussi:',sum(r[3] for r in nontriv))
print('paires avec k3=0 des deux cotes:',sum(r[4] for r in res),' dont k2:',sum(r[3] for r in res if r[4]))
