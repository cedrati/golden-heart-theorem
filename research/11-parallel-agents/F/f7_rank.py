"""Rang du premier zero de d2 parmi les (n,Y) d'une classe (ordre croissant de n), n<=BOUND.
usage: f7_rank.py m BOUND 'w1;w2;...'"""
from flib import *
sys.path.insert(0, os.path.join(HERE,'..','T'))
from tlib import triples, setup
import numpy as np
m=int(sys.argv[1]); BOUND=int(sys.argv[2]); words=[tuple(int(a) for a in s.split(',')) for s in sys.argv[3].split(';')]
t=-m*m-2; D=t*t-4*m*m
def key(n,Y):
    bq=2*m*Y-t; c=(bq*bq-D)//(4*n); g=gcd(gcd(n,abs(bq)),abs(c))
    return (g,canon(n//g,bq//g,c//g))
def Iex(x,n):
    return sum((6*j*j-6*j*n+n*n)*(6*((x*j)%n)**2-6*((x*j)%n)*n+n*n) for j in range(n))
keys={}
for w in words:
    for r in triples(w,12):
        n,A,B=abs(r['n']),r['A'],r['B']
        if n<=1: continue
        sig=(A[0]-B[0])//m; keys[key(n,(sig*B[0])%n)]=w; break
res={w:[0,[]] for w in words}
for n in range(2,BOUND+1):
    if gcd(n,m)!=1 or (12*n*(n*n-1))%5: continue
    Ys=np.arange(n,dtype=np.int64)
    roots=np.nonzero((m*Ys*Ys-t*Ys+m)%n==0)[0]
    if len(roots)==0: continue
    P=None
    for Y in roots:
        Y=int(Y); k=key(n,Y)
        if k not in keys: continue
        w=keys[k]; res[w][0]+=1
        if P is None:
            j=Ys.astype(np.float64); P=(6*j*j-6*j*n+n*n)/n**2
        diff=float(np.dot(P,P[(Ys*Y)%n]-P[(Ys*((Y+m)%n))%n]))*n**4
        tg=12*n*(n*n-1)
        if abs(5*diff-tg)<1e-6*tg and 5*(Iex(Y,n)-Iex((Y+m)%n,n))==tg:
            res[w][1].append((res[w][0]-1,n,Y)); print('zero',w,'rang',res[w][0]-1,'n',n,'Y',Y,flush=True)
for w in words: print(w,'#(n,Y) (avec 5|12n(n^2-1)) =',res[w][0],'zeros (rang,n,Y):',res[w][1])
