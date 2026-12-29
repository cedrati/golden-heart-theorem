"""Vieta-type jumps in three fertile classes: for each orbit of zeros c* (height up to 1,500, data of agent O), look for a small
admissible c0 (denominator < 80) such that the second root f - beta f0 of the parabola k -> d2(P^k c*) is again a zero of smaller height.
Run: python3 vieta_test.py (about 10 minutes)."""
import sys,math,pickle
import os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..','O'))
from fastd2 import D2
from common import adm, canon
for fn in ['gen_1-4-8-3-5_1500.pkl','gen_1-3-8-3-6_1500.pkl','gen_2-2-5-5-5_1500.pkl']:
    d=pickle.load(open(os.path.join(HERE,'..','O',fn),'rb'))
    E,m=d['E'],d['m']; F=D2(E,m)
    def dd(e,N):
        if N<0: e,N=-e,-N
        return F(e,N)
    zeros=sorted([(max(abs(e),N),e,N) for v,e,N in d['orb'] if v==0])
    small=[(e,N) for N in range(1,80) for e in range(-3*N,3*N) if adm(E,m,e,N) and dd(e,N)!=0]
    print(fn, 'zero orbits',len(zeros),'heights',[z[0] for z in zeros][:12])
    zset={(z[1],z[2]) for z in zeros}
    desc=0; nodesc=[]
    for h,e,N in zeros:
        best=None
        for e0,N0 in small:
            t=e*N0-N*e0
            if t==0: continue
            X,Y=e+t*e0,N+t*N0  # P c*, k=1
            g=math.gcd(X,Y); v1=dd(X//g,Y//g); d0=dd(e0,N0)
            # with possible sign: v1 = +-(d0 t (t+beta))
            for s in (1,-1):
                q=s*v1
                if q % (d0*t): continue
                beta=q//(d0*t)-t
                Z=(e-beta*e0, N-beta*N0); g=math.gcd(*Z); Z=(Z[0]//g,Z[1]//g)
                if Z[1]<0: Z=(-Z[0],-Z[1])
                if Z[1]==0 or not adm(E,m,*Z) or dd(*Z)!=0: continue
                cz=canon(E,m and E,*Z) if False else canon(E,*Z)
                hz=max(abs(cz[0]),cz[1])
                if hz<h and (best is None or hz<best[0]): best=(hz,cz,(e0,N0),beta,t)
        if best: desc+=1
        else: nodesc.append((h,e,N))
        if best: print('  zero',(e,N),'h',h,'-> partner orbit h',best[0],best[1],'via c0',best[2],'beta',best[3],'t',best[4], 'k int' if best[3]%best[4]==0 else 'k not int')
    print('  descend:',desc,' no descent:',nodesc[:8])
