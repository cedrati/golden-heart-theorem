"""m=28 : tous les (n,Y), n<=NMAX, pgcd(n,14)=1, 28Y^2+786Y+28=0 mod n ; classe T -> mot ; rang des sols."""
from flib import *
import numpy as np
from collections import defaultdict
NMAX=int(sys.argv[1]) if len(sys.argv)>1 else 20000
m,t=28,-786; D=t*t-4*m*m
L=[x.rstrip('\n').split('\t') for x in open('f1_census.tsv')][1:]
E2w={}
for x in L:
    if x[0]=='28': E2w[(int(x[3]),eval(x[7]))]=(eval(x[1]),x[2])
def T2word(g,v):
    if g==1:   # content-2 words : T=(2x+11y, x+1)
        for (cont,(x,y)),wd in E2w.items():
            if cont==2 and ((2*x+11*y)%22,(x+1)%2)==tuple(v): return wd
    return ('g=%d'%g,)+tuple(v)
byw=defaultdict(list)
for n in range(2,NMAX+1):
    if gcd(n,14)!=1: continue
    Ys=np.arange(n,dtype=np.int64)
    for Y in np.nonzero((m*Ys*Ys-t*Ys+m)%n==0)[0]:
        Y=int(Y); bq=2*m*Y-t; c=(bq*bq-D)//(4*n); g=gcd(gcd(n,abs(bq)),abs(c))
        v=coords((n//g,bq//g,c//g),D//(g*g))
        byw[T2word(g,v)].append((n,Y))
soils={(5,4),(29,7),(29,25),(85,24),(85,39),(811,438)}
for k,lst in sorted(byw.items(),key=lambda kv:kv[1][0][0]):
    ss=[i for i,p in enumerate(lst) if p in soils]
    print(k,'#(n,Y)=%d'%len(lst),'premiers n:',[p[0] for p in lst[:6]],'rangs des sols:',ss, [lst[i] for i in ss])
