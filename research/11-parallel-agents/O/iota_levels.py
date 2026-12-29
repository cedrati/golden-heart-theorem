# iota(c0) = w0 ou beta(c;c0) = det(f,w0)/14 (loi parabolique). Image des orbites de niveau 1680, 4800, 8160, 23520.
import pickle, sys
from fastd2 import D2
from fractions import Fraction as Fr
from scan import act as act_n, key, E, Ei, m
d2=D2(E,m)
D=[pickle.load(open('scan_10000_%d.pkl'%w,'rb')) for w in (0,2)]
small=sorted(sum((d['small'] for d in D),[]))
lev={(e,N):a for a,v,e,N,Qn in small}
def nrm(v): return v if v[1]>0 or (v[1]==0 and v[0]>0) else (-v[0],-v[1])
def canon(c):
    best=c
    for M in (E,Ei):
        x=c
        for _ in range(8):
            x=act_n(M,*x)
            if key(x)<key(best): best=x
    return best
ref=[(e,N) for a,v,e,N,Qn in small[-2:]]
def iota(a,b):
    v0=d2(a,b); P=(1+a*b,-a*a,b*b,1-a*b); rows=[]
    for e,N in ref:
        t=e*b-N*a; x,y=nrm((P[0]*e+P[1]*N,P[2]*e+P[3]*N)); rows.append((e,N,Fr(d2(x,y)-d2(e,N)-v0*t*t, v0*t)))
    (e1,N1,b1),(e2,N2,b2)=rows; det=e1*N2-e2*N1; X=(b1*N2-b2*N1)/det; Y=(e1*b2-e2*b1)/det
    return (-14*Y,14*X)
for L in (7,20,34,98,48,57):
    reps=[(e,N) for a,v,e,N,Qn in small if a==240*L]
    out=[]
    for c in reps:
        w0=iota(*c)
        if w0[0].denominator==1 and w0[1].denominator==1:
            ci=canon(nrm((int(w0[0]),int(w0[1])))); out.append('%d/%d->%d/%d[%s]'%(c[0],c[1],ci[0],ci[1],lev.get(ci,0)//240 if ci in lev else 'h>1e4' if key(ci)[0]>10000 else '?'))
        else: out.append('%d/%d->non entier(den %d)'%(c[0],c[1],max(w0[0].denominator,w0[1].denominator)))
    print('niveau %d :'%L,'; '.join(out))
