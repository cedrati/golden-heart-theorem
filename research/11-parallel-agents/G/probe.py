import sys; sys.path.insert(0,'../C'); sys.path.insert(0,'../O')
from lib import *
from fractions import Fraction as F
rows=readtsv(BASE+'coincidences.tsv')
for r in rows[:12]+[x for x in rows if x[1]=='2 2 5 5 5']:
    m=int(r[0]); w=list(map(int,r[1].split())); s,a,b=map(int,r[2:])
    E=Eof(w); M=Mof(E)
    print(m,w,E,'s,a,b',s,a,b)
    for (e,N) in [(b,s),(s,b),(-a,s),(s,-a),(a,s),(-s,a),(s,a),(-b,s)]:
        if N<0: e,N=-e,-N
        if gcd(e,N)!=1: continue
        D,cp=Dc(E,m,M,e,N)
        if D is not None: print('   ',(e,N),cp,'D0' if D.iszero() else 'D!=0')
