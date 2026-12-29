"""Is D_{E.c}(u) = +-u^k D_c(1/u) (coefficients reversed) in other classes? 3 fertile, 3 sterile and the mirror twin, 15 admissible c each.
Run: python3 D_mirror_classes.py (several minutes). Output: D_mirror_classes.txt"""
import sys,math; import os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from lib import Mof,Dc,cprime,Eof
from collections import Counter
rows=[l.rstrip('\n').split('\t') for l in open(os.path.join(HERE,'..','..','10-first-seeds','classes.tsv')) if not l.startswith('#')][1:]
pick=[r for r in rows if r[2]=='GIVES'][:3]+[r for r in rows if r[2]=='NONE'][5:8]+[r for r in rows if r[2]=='OPEN'][1:]
for r in pick:
    m=int(r[0]); w=tuple(map(int,r[1].split())); E=Eof(w); M=Mof(E); C=Counter(); cnt=0
    for N in range(1,400):
        for e in range(-2*N,2*N):
            if math.gcd(e,N)!=1 or cprime(E,m,e,N) is None: continue
            X,Y=E[0]*e+E[1]*N,E[2]*e+E[3]*N; k=math.gcd(X,Y); X//=k;Y//=k; f=Y<0
            if f: X,Y=-X,-Y
            if cprime(E,m,X,Y) is None: C['E.c not admissible']+=1; cnt+=1; continue
            a=Dc(E,m,M,e,N)[0].coeffs(); b=Dc(E,m,M,X,Y)[0].coeffs()
            C[(f,'+rev' if b==a[::-1] else '-rev' if b==[-x for x in a[::-1]] else 'NONE')]+=1; cnt+=1
            if cnt>=15: break
        if cnt>=15: break
    print(r[0],r[1],r[2],dict(C),flush=True)
