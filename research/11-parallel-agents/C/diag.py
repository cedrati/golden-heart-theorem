import sys,math; sys.path.insert(0,'/tmp/agents/C')
from lib import *
from semi2 import fixed,cfx,semis_of
from collections import Counter
for w in [(1,9,11,2,2),(1,4,8,3,5),(1,1,1,1,5,5,5)]:
    E=Eof(w); m=math.isqrt(-E[0]-E[3]); A=(E[0]-1,E[1],E[2],E[3]-1)
    from sympy import factorint
    C=Counter()
    for x in fixed(E):
        for s in semis_of(cfx(x,30)):
            p,r=s.numerator,s.denominator
            v=(A[0]*p+A[1]*r, A[2]*p+A[3]*r)
            key=tuple((pp, v[0]%pp**k==0 and v[1]%pp**k==0) for pp,k in factorint(m).items())
            C[key]+=1
    print(w,m,dict(C))
print('---')
for w in [(1,9,11,2,2),(1,4,8,3,5)]:
    E=Eof(w); m=math.isqrt(-E[0]-E[3]); A=(E[0]-1,E[1],E[2],E[3]-1)
    for x in fixed(E):
        for s in sorted(semis_of(cfx(x,12)),key=lambda s:s.denominator):
            p,r=s.numerator,s.denominator
            v=(A[0]*p+A[1]*r, A[2]*p+A[3]*r)
            if v[0]%m==0 and v[1]%m==0: print(w,(p,r),cf(p,r),'gcd/m',math.gcd(*v)//m)
