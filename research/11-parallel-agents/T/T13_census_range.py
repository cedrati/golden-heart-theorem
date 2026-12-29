"""Recensement T7 sur n dans [N0,N1] (option 'prime' : n premiers seulement), puis test de coincidence (T11)."""
import numpy as np, sys, pickle
from math import gcd
from collections import defaultdict
from sympy import isprime
N0,N1=int(sys.argv[1]),int(sys.argv[2]); only_p=len(sys.argv)>3
exec(open('T7_census.py').read().split("tot=0")[0].split("NMAX=")[0])
def Ivec(n):
    j=np.arange(n,dtype=np.int64); P=(6*j*j-6*j*n+n*n).astype(np.int64)
    return {x:int(np.dot(P,P[(j*x)%n])) for x in range(1,n) if gcd(x,n)==1}
def canon(x,n):
    return min(x%n,(-x)%n,pow(x,-1,n),(-pow(x,-1,n))%n)
res=[]
for n in range(max(3,N0),N1+1):
    if (12*n*(n*n-1))%5 or (only_p and not isprime(n)): continue
    I=Ivec(n); target=12*n*(n*n-1)//5; byval=defaultdict(set)
    for x,v in I.items(): byval[v].add(canon(x,n))
    seen=set()
    for x,v in I.items():
        for xb in byval.get(v+target,()):
            k=(canon(x,n),xb)
            if k not in seen: seen.add(k); res.append((n,)+k)
fn='census_%d_%d%s.pkl'%(N0,N1,'p' if only_p else ''); pickle.dump(res,open(fn,'wb')); print(fn,len(res))
