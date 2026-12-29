import sys,collections
from math import isqrt
from sympy import factorint
f=sys.argv[1]
L=[tuple(map(int,l.split())) for l in open(f)]
by=collections.defaultdict(list)
for n,Y,d in L: by[d].append((n,Y))
cnt=collections.Counter(); ex=[]
for d,S in by.items():
    ns=sorted(set(n for n,Y in S))
    for i,a in enumerate(ns):
        for b in ns[i+1:]:
            if b%a==0:
                q=b//a; s=isqrt(q)
                if s*s==q: cnt[s]+=1; ex.append((d//240,a,b,s))
print(sorted(cnt.items())[:40])
for e in ex[:30]: print(e, factorint(e[3]))
