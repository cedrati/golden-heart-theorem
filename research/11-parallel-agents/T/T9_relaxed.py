"""Probleme relache pour m=28, t=-786 (jumelles ET (2,2,5,5,5)) : pour tout n <= NMAX premier a 14 et toute racine
Y de 28Y^2 - tY + 28 = 0 mod n, tester  I(Y) - I(Y+28) = 12 n (n^2-1)/5  (<=> d2 = 0), I = 36 n^4 S22.
On note la classe de forme [n, 2mY-t, C] de chaque solution, et l'ecart minimal normalise pour la classe jumelles."""
import numpy as np, sys
from math import gcd
from formclass import canon
from collections import Counter
m,t=28,-786; D=t*t-4*m*m
TW=(-560,590,119); FE=(-313,472,313)
NMAX=int(sys.argv[1]) if len(sys.argv)>1 else 1000
def I(x,n,P,j):
    return int(np.dot(P,P[(j*x)%n]))
sols=[]; cnt=Counter(); best={}
for n in range(3,NMAX+1):
    if gcd(n,14)!=1: continue
    roots=[Y for Y in range(n) if (m*Y*Y-t*Y+m)%n==0]
    if not roots: continue
    j=np.arange(n,dtype=np.int64); P=(6*j*j-6*j*n+n*n).astype(np.int64)
    for Y in roots:
        bq=2*m*Y-t; c=canon(n,bq,(bq*bq-D)//(4*n))
        lab='TW' if c==TW else ('FE' if c==FE else str(c))
        cnt[lab]+=1
        diff=I(Y,n,P,j)-I((Y+m)%n,n,P,j); target=12*n*(n*n-1)
        # equation : 5*diff == target
        if 5*diff==target: sols.append((n,Y,lab))
        r=(5*diff-target)/target   # = -d2*eps/(2n - 2/n) ... ecart relatif
        if lab not in best or abs(r)<abs(best[lab][0]): best[lab]=(r,n,Y)
print('NMAX',NMAX,'nb (n,Y) par classe:',dict(cnt))
print('solutions d2=0 :',len(sols), Counter(s[2] for s in sols))
print('exemples:',sols[:15])
print('ecart relatif min |d2|/(2n-2/n) par classe:',best)
