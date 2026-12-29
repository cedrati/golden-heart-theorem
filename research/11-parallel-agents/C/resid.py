import sys,math,pickle; sys.path.insert(0,'/tmp/agents/C')
from jet2 import *
from scan2 import scan
from sympy import primerange, factorint
from functools import reduce
def collect(E,m,NM,EW):
    V=[]
    scan(E,m,NM,EW,lambda e,N,cp,v: V.append(v))
    return V
if __name__=='__main__':
    w=tuple(map(int,sys.argv[1].split())); E=Eof(w); m=math.isqrt(-E[0]-E[3])
    V=collect(E,m,int(sys.argv[2]),int(sys.argv[3]))
    g=reduce(math.gcd,V); print('n',len(V),'gcd',g,factorint(g))
    W=[v//g for v in V]
    miss=[p for p in primerange(2,400) if all(x%p for x in W)]
    print('premiers p<400 avec d2/g jamais 0 mod p:',miss)
    for p in miss[:5]:
        from collections import Counter; print(p,sorted(Counter(x%p for x in W).items()))
