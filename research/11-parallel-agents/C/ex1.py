import sys,pickle; sys.path.insert(0,'/tmp/agents/C')
from lib import *
from flint import fmpz_poly
from math import gcd
def info(D):
    c=D.coeffs(); 
    # order at u=1
    p=D.p; k=0; X=fmpz_poly([-1,1])
    while p!=0 and p(1)==0: p=p//X; k+=1   # exact division
    ct=0
    for x in c: ct=gcd(ct,x)
    return dict(lo=D.lo(),hi=D.hi(),w=D.hi()-D.lo(),lead=c[-1],low=c[0],ord1=k,val1=int(p(1)) if p!=0 else 0,
                vm1=D.ev(-1),content=ct,par=set((i+D.s)%2 for i,x in enumerate(c) if x))
def scan(E,m,NM,EW=3):
    M=Mof(E); out=[]
    for N in range(0,NM+1):
        for e in ([1] if N==0 else range(-EW*N,EW*N+1)):
            if gcd(e,N)!=1: continue
            D,cp=Dc(E,m,M,e,N)
            if cp is None: continue
            out.append(((e,N),cp,info(D) if not D.iszero() else 'ZERO'))
    return out
if __name__=='__main__':
    w=tuple(map(int,sys.argv[1].split())); NM=int(sys.argv[2]); E=Eof(w); import math; m=math.isqrt(-E[0]-E[3])
    for c,cp,I in scan(E,m,NM):
        print(c,cf(*c),cp,I if I=='ZERO' else {k:I[k] for k in ('lo','hi','w','lead','low','ord1','val1','vm1','content')})
