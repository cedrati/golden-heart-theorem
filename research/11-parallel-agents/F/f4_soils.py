"""Sols (zeros de d2) des classes fertiles de m=28 : (n, Y), factorisation de n, classe T, classes qui representent n."""
from flib import *
sys.path.insert(0, os.path.join(HERE,'..','T'))
from tlib import triples, setup
from tlib2 import S22i
from fractions import Fraction as F
from sympy import factorint
import pickle
Nmax=int(sys.argv[1]) if len(sys.argv)>1 else 25
words=[(2,2,5,5,5),(1,27,27),(1,4,8,3,5),(1,5,3,8,4),(1,1,1,2,1,2,1,2,6),(1,1,1,6,2,1,2,1,2)]
out={}
seen=set()
for w in words:
    E,m,M,h=setup(w); t=E[0]+E[3]-2; D=t*t-4*m*m
    sols=[]; nadm=0
    for r in triples(w,Nmax):
        n,A,B=abs(r['n']),r['A'],r['B']
        if n<=1: continue
        sig=(A[0]-B[0])//m; Y=(sig*B[0])%n
        if (w,n,Y) in seen: continue
        seen.add((w,n,Y)); nadm+=1
        if n>200000: continue
        a=(Y+m)%n
        d2=30*n*n*(S22i(Y,n)-S22i(a,n))-2*n+F(2,n)
        if d2==0:
            bq=2*m*Y-t; c=(bq*bq-D)//(4*n)
            sols.append((n,Y,factorint(n),coords((n,bq,c),D),(r['e'],r['N'])))
    out[w]=sols
    print(w,'#(n,Y) distincts',nadm,'#sols',len(sols))
    for s in sols: print('   ',s)
pickle.dump(out,open('f4_soils.pkl','wb'))
