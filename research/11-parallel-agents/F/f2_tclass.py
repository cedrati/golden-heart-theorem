"""Classe de T : forme [n, 2mY-t, .] (disc m^4+4) pour chaque mot de m donne ; lien avec la classe de E."""
from flib import *
sys.path.insert(0, os.path.join(HERE,'..','T'))
from tlib import triples, setup
from collections import Counter, defaultdict
import pickle
mm=int(sys.argv[1]) if len(sys.argv)>1 else 28
Nmax=int(sys.argv[2]) if len(sys.argv)>2 else 10
L=[x.rstrip('\n').split('\t') for x in open('f1_census.tsv')][1:]
res={}
for x in L:
    if int(x[0])!=mm: continue
    w=eval(x[1]); E,m,M,h=setup(w); t=E[0]+E[3]-2; D=t*t-4*m*m
    cl=Counter()
    for r in triples(w,Nmax):
        n,A,B=abs(r['n']),r['A'],r['B']
        if n<=1: continue
        sig=(A[0]-B[0])//m; Y=(sig*B[0])%n
        bq=2*m*Y-t; c=(bq*bq-D)//(4*n)
        g=gcd(gcd(n,abs(bq)),abs(c))
        cl[(g,)+coords((n//g,bq//g,c//g),D//(g*g))]+=1
    eE=eval(x[7]); 
    res[w]=(x[2],int(x[3]),eE,dict(cl))
    print(x[2],w,'content',x[3],'E coords',eE,'T classes',dict(cl))
pickle.dump(res,open('f2_tclass_%d.pkl'%mm,'wb'))
