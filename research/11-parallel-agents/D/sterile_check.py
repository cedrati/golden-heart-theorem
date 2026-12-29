import sys,pickle,re; sys.path.insert(0,'/tmp/agents/D')
from lib import *
from fractions import Fraction
import sympy as sp
rows=[]
for l in open('/home/claude/golden-heart-theorem/research/10-first-seeds/classes.tsv'):
    if l.startswith('#') or l.startswith('a-b'): continue
    m,w,st,r=l.rstrip('\n').split('\t'); rows.append((int(m),tuple(map(int,w.split())),st,r))
from collections import Counter
res=Counter(); fails=[]
q=sp.symbols('q')
for m,w,st,r in rows:
    if st!='NONE' or r=='ideal': continue
    h=imul(Eof(w),W)
    if r.startswith('negative'):
        t=Fraction(r.split('=')[1]); assert abs(t)<2
        R=Ring([Fraction(1),-t,Fraction(1)]); d=R.det(R.M(h))
        ok = d[1]==0 and d[0]<0
        res['neg',ok]+=1
        if not ok: fails.append((m,w,r,d))
    elif ' at t=' in r:
        l=int(r.split()[2]); t=int(r.split('=')[1])
        R=Ring([1,-t,1],l); M=R.M(h); d=R.det(M)
        nonsq = pow((t*t-4)%l,(l-1)//2,l)==l-1 if l>2 else None
        ok = nonsq and R.iszero(d) and any(not R.iszero(M[i][j]) for i in (0,1) for j in (0,1))
        res['ffield',ok]+=1
        if not ok: fails.append((m,w,r))
    else:
        l=int(r.split()[2]); P=eval(r[r.index('['):])[::-1]  # low->high in q
        Pq=sp.Poly(P[::-1],q,modulus=l)
        irr=Pq.is_irreducible; selfrec=[c% l for c in P]==[(c*P[0]) % l for c in P[::-1]] or [c% l for c in P]==[c% l for c in P[::-1]]
        notone = sum(P)%l!=0
        Fu=[0]*(2*len(P)-1)
        for i,c in enumerate(P): Fu[2*i]=c
        R=Ring(Fu,l); M=R.M(h); d=R.det(M)
        # parity purity: M00,M11 even in u, M01,M10 odd
        par = all(all(c==0 for k,c in enumerate(M[i][j]) if k%2!=(i+j)%2) for i in (0,1) for j in (0,1))
        ok = irr and selfrec and notone and par and R.iszero(d) and any(not R.iszero(M[i][j]) for i in (0,1) for j in (0,1))
        res['qpoly',ok]+=1
        if not ok: fails.append((m,w,r,irr,selfrec,notone,par))
print(res); print(fails[:10])
