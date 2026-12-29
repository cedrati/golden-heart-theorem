import sys,math,pickle; sys.path.insert(0,'/tmp/agents/C')
from lib import *
from collections import Counter
def lov(v): return min(x.lo() for x in v if not x.iszero())
def hiv(v): return max(x.hi() for x in v if not x.iszero())
def adm(E,m,NM,EW):
    A=(E[0]-1,E[1],E[2],E[3]-1)
    for N in range(1,NM+1):
        for er in range(m):
            if (A[0]*er+A[1]*N)%m or (A[2]*er+A[3]*N)%m: continue
            lo=-EW*N; e0=lo+((er-lo)%m)
            for e in range(e0,EW*N+1,m):
                if gcd(e,N)!=1: continue
                cp=cprime(E,m,e,N)
                if cp: yield e,N,cp
def stats(E,m,NM,EW,xs):
    M=Mof(E); C=Counter(); hits=[]
    for e,N,cp in adm(E,m,NM,EW):
        v=vc(e,N); w=vc(*cp); Mv=mv(M,v)
        dl=lov(Mv)-lov(w); dh=hiv(Mv)-hiv(w)
        C[dh-dl]+=1
        if dh-dl==xs: hits.append((e,N))
    return C,hits
if __name__=='__main__':
    w=tuple(map(int,sys.argv[1].split())); E=Eof(w); m=math.isqrt(-E[0]-E[3])
    C,h=stats(E,m,int(sys.argv[2]),int(sys.argv[3]),26)
    print(sorted(C.items())); print('hits span=26:',len(h),h[:20])
