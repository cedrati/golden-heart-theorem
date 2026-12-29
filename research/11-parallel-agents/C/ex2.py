import sys,pickle; sys.path.insert(0,'/tmp/agents/C')
from lib import *
from math import gcd
def lov(v): return min(x.lo() for x in v if not x.iszero())
def hiv(v): return max(x.hi() for x in v if not x.iszero())
def depths(E,m,M,e,N):
    cp=cprime(E,m,e,N)
    if cp is None: return None
    v=vc(e,N); w=vc(*cp); Mv=mv(M,v); D=det2(Mv,w)
    if D.iszero(): return cp,'ZERO',lov(Mv)-lov(w),hiv(Mv)-hiv(w)
    return cp,(D.lo()-lov(Mv)-lov(w), hiv(Mv)+hiv(w)-D.hi()),lov(Mv)-lov(w),hiv(Mv)-hiv(w)
if __name__=='__main__':
    w=tuple(map(int,sys.argv[1].split())); NM=int(sys.argv[2]); E=Eof(w); import math; m=math.isqrt(-E[0]-E[3])
    M=Mof(E); from collections import Counter; C=Counter()
    for N in range(0,NM+1):
        for e in ([1] if N==0 else range(-3*N,3*N+1)):
            if gcd(e,N)!=1: continue
            r=depths(E,m,M,e,N)
            if r is None: continue
            C[r[1]]+=1
            if len(sys.argv)>3: print((e,N),cf(e,N),r)
    print(sorted(C.items(),key=str))
