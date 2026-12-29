from tlib import *
from collections import Counter
from fractions import Fraction as F
from tlib2 import S22i
for w in [(1,9,11,2,2),(1,3,3),(1,2,2),(3,3,3),(1,1,7),(2,2,5,5,5)]:
    E,m,M,h=setup(w); t=E[0]+E[3]-2
    T=triples(w,30); st=Counter()
    for x in T:
        n,a,b,A,B=x['n'],x['a'],x['b'],x['A'],x['B']
        if n<=1: continue
        s=1 if B[2]>0 else -1      # orientation used by col()
        bb=(s*B[0])%n; aa=(s*A[0])%n
        assert bb==b and aa==a
        # unnormalised: B11 mod n satisfies m X^2 - t X + m ; a = B11 + sigma m
        X=B[0]%n
        sig=A[0]-B[0]
        q=(m*X*X - t*X + m)%n
        d2=x['eps']*(30*n*n*(S22i(b,n)-S22i(a,n))-2*n+F(2,n))
        st[(q==0, sig//m, s, d2==0)]+=1
    print(w,'m',m,'t',t,dict(st))
