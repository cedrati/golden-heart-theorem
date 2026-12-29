"""Version rapide de T9 : criblage en flottant, verification exacte des quasi-solutions."""
import numpy as np, sys
from math import gcd
from formclass import canon
from collections import Counter, defaultdict
m,t=28,-786; D=t*t-4*m*m
TW=(-560,590,119); FE=(-313,472,313)
NMAX=int(sys.argv[1]); N0=int(sys.argv[2]) if len(sys.argv)>2 else 3
def Iexact(x,n):
    tot=0
    for j in range(n):
        s=(x*j)%n; tot+=(6*j*j-6*j*n+n*n)*(6*s*s-6*s*n+n*n)
    return tot
sols=[]; cnt=Counter(); best={}; tw_small=[]
for n in range(N0,NMAX+1):
    if gcd(n,14)!=1 or (12*n*(n*n-1))%5: 
        continue
    # racines de 28Y^2 - tY + 28 mod n : via sympy-free brute force sur n est O(n) ; ok
    Ys=np.arange(n,dtype=np.int64)
    roots=np.nonzero((m*Ys*Ys - t*Ys + m)%n==0)[0] if n<3_000_000 else []
    if len(roots)==0: continue
    j=Ys.astype(np.float64); P=(6*j*j-6*j*n+n*n)/n**2   # normalise
    for Y in roots:
        Y=int(Y)
        q1=P[(Ys*Y)%n]; q2=P[(Ys*((Y+m)%n))%n]
        diff=float(np.dot(P,q1-q2))*n**4   # = I(Y)-I(Y+m)
        target=12*n*(n*n-1)
        r=(5*diff-target)/target
        bq=2*m*Y-t; c=canon(n,bq,(bq*bq-D)//(4*n))
        lab='TW' if c==TW else ('FE' if c==FE else str(c))
        cnt[lab]+=1
        if abs(r)<1e-6:
            ok=5*(Iexact(Y,n)-Iexact((Y+m)%n,n))==target
            if ok: sols.append((n,Y,lab))
        if lab=='TW': tw_small.append((abs(r),n,Y))
        if lab not in best or abs(r)<abs(best[lab][0]): best[lab]=(round(r,4),n,Y)
print('n in [%d,%d]; nb (n,Y) TW=%d FE=%d total=%d, classes=%d'%(N0,NMAX,cnt['TW'],cnt['FE'],sum(cnt.values()),len(cnt)))
print('solutions exactes:',len(sols),Counter(s[2] for s in sols))
print(sols[:30])
tw_small.sort(); print('TW : 8 plus petits |r| = |d2|/(2n-2/n) :',[(round(a,4),n,Y) for a,n,Y in tw_small[:8]])
print('classes avec solution:',sorted(set(s[2] for s in sols)))
