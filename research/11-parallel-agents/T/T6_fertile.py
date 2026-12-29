"""Classes fertiles : les zeros de d2 sont-ils tous des D_c = 0 ? Forme des (Y, n) aux zeros."""
from tlib import *
from tlib2 import S22i
from fractions import Fraction as F
from collections import Counter
from math import gcd
def cfr(p,q):
    out=[]
    while q: out.append(p//q); p,q=q,p-(p//q)*q
    return out
for w in [(1,3,3),(1,2,2),(3,3,3),(2,2,5,5,5)]:
    E,m,M,h=setup(w); t=E[0]+E[3]-2
    T=triples(w,30); st=Counter(); ex=[]
    for x in T:
        n,A,B=abs(x['n']),x['A'],x['B']
        if n<=1: continue
        sig=(A[0]-B[0])//m; Y=(sig*B[0])%n; a=(Y+m)%n
        d2=x['eps']*(30*n*n*(S22i(Y,n)-S22i(a,n))-2*n+F(2,n))
        D=Sig(B)-U*Jw(A)
        iso = (a-Y)%n==0 or (a+Y)%n==0 or (a*Y-1)%n==0 or (a*Y+1)%n==0
        # lambda = a/Y mod n
        lam=(a*pow(Y,-1,n))%n if gcd(Y,n)==1 else None
        st[(d2==0, D.iszero(), iso)]+=1
        if d2==0 and len(ex)<6: ex.append((n,Y,a,lam,cfr(Y,n),cfr(a,n)))
    print(w,'m',m,'(d2=0, D=0, L(n,a)=L(n,b)) :',dict(st))
    for e in ex: print('   n,Y,a=Y+m,lam, cf(Y/n), cf(a/n):',e)
