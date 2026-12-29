"""Relation (a,b) : avec sigma=(A11-B11)/m, Y = sigma*B11 mod n verifie m Y^2 - t Y + m = 0 mod n (t = trE-2),
et sigma*A11 = Y + m. Verifie aussi d2 = eps[30n^2(S22(Y,n)-S22(Y+m,n)) - 2n + 2/n]."""
from tlib import *
from tlib2 import S22i
from fractions import Fraction as F
from collections import Counter
import sys
Nmax=int(sys.argv[1]) if len(sys.argv)>1 else 30
for w in [(1,9,11,2,2),(1,3,3),(1,2,2),(3,3,3),(1,1,7),(2,2,5,5,5)]:
    E,m,M,h=setup(w); t=E[0]+E[3]-2
    T=triples(w,Nmax); st=Counter()
    for x in T:
        n,A,B=x['n'],x['A'],x['B']; n=abs(n)
        if n<=1: continue
        sig=(A[0]-B[0])//m; assert abs(sig)==1
        Y=(sig*B[0])%n; assert (sig*A[0]-Y-m)%n==0
        q=(m*Y*Y-t*Y+m)%n
        d2=x['eps']*(30*n*n*(S22i(Y,n)-S22i(Y+m,n))-2*n+F(2,n))
        d2K=x['eps']*(30*n*n*(S22i(x['b'],n)-S22i(x['a'],n))-2*n+F(2,n))
        st[(q==0, d2==d2K, d2==0)]+=1
    print(w,'m',m,'t',t,'disc t^2-4m^2 =',t*t-4*m*m,dict(st))
