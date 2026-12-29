"""Recensement : pour n <= NMAX, toutes les paires (x, x') d'unites mod n avec
I(x') - I(x) = 12 n (n^2-1)/5, ou I(x) = 36 n^4 S22(x,n) (entier).  (x' joue le role de b, x de a :
d2 = 0 <=> S22(b)-S22(a) = (n^2-1)/(15 n^3)).  Classes modulo x -> +-x^{+-1}."""
import numpy as np, sys
from math import gcd
from collections import defaultdict
NMAX=int(sys.argv[1]) if len(sys.argv)>1 else 200
def Ivec(n):
    j=np.arange(n,dtype=np.int64)
    P=np.array([6*k*k-6*k*n+n*n for k in range(n)],dtype=np.int64)
    out={}
    for x in range(1,n):
        if gcd(x,n)!=1: continue
        out[x]=int(np.dot(P,P[(j*x)%n]))
    return out
def canon(x,n):
    c=[x%n,(-x)%n,pow(x,-1,n),(-pow(x,-1,n))%n]; return min(c)
tot=0; res=[]
for n in range(3,NMAX+1):
    if (12*n*(n*n-1))%5: continue
    I=Ivec(n); target=12*n*(n*n-1)//5
    byval=defaultdict(set)
    for x,v in I.items(): byval[v].add(canon(x,n))
    seen=set()
    for x,v in I.items():
        for xb in byval.get(v+target,()):
            key=(canon(x,n),xb)
            if key in seen: continue
            seen.add(key); res.append((n,key[0],xb))
print('n<=%d : %d paires (a,b) a classes pres'%(NMAX,len(res)))
import pickle; pickle.dump(res,open('census_%d.pkl'%NMAX,'wb'))
for r in res[:40]: print(r)
