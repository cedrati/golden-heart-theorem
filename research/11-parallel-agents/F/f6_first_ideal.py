"""Pour chaque m<=MMAX : (n,Y) de norme croissante, classe T -> mot ; d2 exact aux K premiers (n,Y) de chaque classe.
Question : dans une classe fertile, la sol est-elle le plus petit (n,Y) ? Une classe NONE a-t-elle un zero (test de 'classe <=> admissible') ?"""
from flib import *
sys.path.insert(0, os.path.join(HERE,'..','T'))
from tlib import triples, setup
import numpy as np
from collections import defaultdict
MMAX=int(sys.argv[1]); BOUND=int(sys.argv[2]); K=int(sys.argv[3])
MMIN=int(sys.argv[4]) if len(sys.argv)>4 else 1
rows=readtsv(os.path.join(BASE,'classes.tsv'))
def I(x,n):
    j=np.arange(n,dtype=object); s=(x*j)%n
    return int(np.sum((6*j*j-6*j*n+n*n)*(6*s*s-6*s*n+n*n)))
def key(n,Y,m,t,D):
    bq=2*m*Y-t; c=(bq*bq-D)//(4*n); g=gcd(gcd(n,abs(bq)),abs(c))
    return (g,canon(n//g,bq//g,c//g))
def iszero(n,Y,m):
    return 5*(I(Y%n,n)-I((Y+m)%n,n))==12*n*(n*n-1)
for m in range(MMIN,MMAX+1):
    words=[(tuple(int(x) for x in r[1].split()),r[2]) for r in rows if int(r[0])==m]
    t=-m*m-2; D=t*t-4*m*m
    k2w={}; nadm=0
    for w,st in words:
        found=None
        for Nmax in (6,12,20):
            for r in triples(w,Nmax):
                n,A,B=abs(r['n']),r['A'],r['B']
                if n<=1: continue
                sig=(A[0]-B[0])//m; Y=(sig*B[0])%n; found=key(n,Y,m,t,D); break
            if found: break
        if found:
            k2w.setdefault(found,[]).append((w,st))
    byk=defaultdict(list)
    for n in range(2,BOUND+1):
        if gcd(n,m)!=1: continue
        Ys=np.arange(n,dtype=np.int64)
        for Y in np.nonzero((m*Ys*Ys-t*Ys+m)%n==0)[0]:
            kk=key(n,int(Y),m,t,D)
            if len(byk[kk])<K: byk[kk].append((n,int(Y)))
    for kk,ws in k2w.items():
        lst=byk.get(kk,[]); w=ws if len(ws)>1 else ws[0][0]; st='/'.join(sorted(set(x[1] for x in ws)))
        z=[iszero(n,Y,m) for n,Y in lst]
        if st!='NONE' or any(z):
            print(m,st,w,'premiers (n,Y):',lst[:4],'zeros aux rangs',[i for i,b in enumerate(z) if b])
    unk=[kk for kk in byk if kk not in k2w]
    print(m,'#mots',len(words),'#classes vues par c admissible',len(k2w),'#classes T sans mot',len(unk),flush=True)
