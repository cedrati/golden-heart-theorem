"""R(n,Y) = 5(I(Y)-I(Y+m)) - 12n(n^2-1) (R=0 <=> d2=0) : residus modulo l^k, classe par classe (m=28).
Cherche un module ou 0 est interdit pour les jumelles mais pas ailleurs."""
from flib import *
sys.path.insert(0, os.path.join(HERE,'..','T'))
from tlib import triples
import numpy as np
from collections import defaultdict
m=28; t=-786; D=t*t-4*m*m; BOUND=int(sys.argv[1])
words=[(1,9,11,2,2),(1,1,1,2,1,2,1,2,6)]
def key(n,Y):
    bq=2*m*Y-t; c=(bq*bq-D)//(4*n); g=gcd(gcd(n,abs(bq)),abs(c)); return (g,canon(n//g,bq//g,c//g))
keys={}
for w in words:
    for r in triples(w,12):
        n,A,B=abs(r['n']),r['A'],r['B']
        if n<=1: continue
        sig=(A[0]-B[0])//m; keys[key(n,(sig*B[0])%n)]=w; break
def I(x,n):
    j=np.arange(n,dtype=object); s=(x*j)%n
    return int(np.sum((6*j*j-6*j*n+n*n)*(6*s*s-6*s*n+n*n)))
mods=[343,421,73,49,125]
res=defaultdict(lambda: defaultdict(set)); cnt=defaultdict(int)
for n in range(2,BOUND+1):
    if gcd(n,m)!=1: continue
    Ys=np.arange(n,dtype=np.int64)
    for Y in np.nonzero((m*Ys*Ys-t*Ys+m)%n==0)[0]:
        Y=int(Y)
        k=key(n,Y)
        if k not in keys: continue
        w=keys[k]; R=5*(I(Y,n)-I((Y+m)%n,n))-12*n*(n*n-1); cnt[w]+=1
        for q in mods: res[w][q].add(R%q)
for w in words:
    print(w,'#',cnt[w],'modules ou 0 n apparait pas:',[q for q in mods if 0 not in res[w][q]])
for w in words:
    for q in (421,73):
        S=res[w][q]; print(w,q,'#residus distincts',len(S),'sur',cnt[w],'tirages; residus quadratiques parmi eux:',sum(1 for x in S if x and pow(x,(q-1)//2,q)==1),'non-residus:',sum(1 for x in S if x and pow(x,(q-1)//2,q)==q-1))
