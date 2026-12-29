# "Reflexions" : par la loi d2(P^k c) = d2(c) + d2(c0)(k^2 t^2 + k t beta), k -> d2(P^k c) est une parabole
# symetrique ; si t | beta, sigma_{c0}(c) = P_{c0}^{-beta/t} c a EXACTEMENT le meme d2 que c.
# On cherche ces liens entre orbites de petit |d2| (jumelles), avec c, c0 parcourant les reps canoniques et leurs images E^{+-1}.
import pickle, math, sys
from fastd2 import D2
sys.path.insert(0,'../C'); from lib import Eof
from collections import defaultdict
from scan import is_canon, act as act_n, key, E, Ei, m
d2=D2(E,m)
D=[pickle.load(open('scan_10000_%d.pkl'%w,'rb')) for w in (0,2)]
small=sorted(sum((d['small'] for d in D),[]))
def canon(c):
    best=c
    for M in (E,Ei):
        x=c
        for _ in range(8):
            x=act_n(M,*x)
            if key(x)<key(best): best=x
    return best
def nrm(v): return v if v[1]>0 or (v[1]==0 and v[0]>0) else (-v[0],-v[1])
lev={(e,N):a for a,v,e,N,Qn in small}
def images(c): return [c,nrm(act_n(E,*c)),nrm(act_n(Ei,*c))]
C0=[(e,N) for a,v,e,N,Qn in small if a<=240*34]
targets=[(e,N) for a,v,e,N,Qn in small if a<=240*34]
links=defaultdict(set); nonint=0
ref=[(e,N) for a,v,e,N,Qn in small[-2:]]
def wvec(a,b):
    v0=d2(a,b); P=(1+a*b,-a*a,b*b,1-a*b); rows=[]
    for e,N in ref:
        t=e*b-N*a; x,y=nrm((P[0]*e+P[1]*N,P[2]*e+P[3]*N)); rows.append((e,N,d2(x,y)-d2(e,N)-v0*t*t, v0*t))
    from fractions import Fraction as Fr
    (e1,N1,r1,s1),(e2,N2,r2,s2)=rows; b1,b2=Fr(r1,s1),Fr(r2,s2); det=e1*N2-e2*N1
    return (b1*N2-b2*N1)/det,(e1*b2-e2*b1)/det   # beta = X e + Y N
cache={}
for c0r in C0:
  for c0 in images(c0r):
    a,b=c0; X,Y=wvec(a,b)
    for cr in targets:
      for c in images(cr):
        e,N=c; t=e*b-N*a
        if t==0: continue
        beta=X*e+Y*N
        if beta.denominator!=1: nonint+=1; continue
        beta=int(beta)
        if beta%t: continue
        k=-beta//t
        if k==0: continue
        P=(1+k*a*b,-k*a*a,k*b*b,1-k*a*b); img=nrm((P[0]*e+P[1]*N,P[2]*e+P[3]*N))
        assert abs(d2(*img))==abs(d2(*c))
        ci=canon(img)
        links[(lev[cr]//240,cr)].add((ci, lev.get(ci,'h>10000' if key(ci)[0]>10000 else '?'), c0r, k))
print('beta non entier:',nonint)
for (l,cr),S in sorted(links.items()):
    print('niveau %d  %d/%d ->'%(l,*cr), sorted(S, key=lambda s: key(s[0]))[:8])
