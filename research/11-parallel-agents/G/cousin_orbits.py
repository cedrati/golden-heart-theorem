import sys,math; sys.path.insert(0,'.')
from census import *
from lib import gmat
from strip import mul, inv
E=Eof((2,2,5,5,5)); m=28
def P(c):
    g=gmat(*c); return mul(mul(g,(1,1,0,1)),inv(g))
soils=[(5,2),(285,86)]
seen={canon(E,*s):s for s in soils}
frontier=list(soils); allp=[]
gens=[P(s) for s in soils]
# BFS: apply P_s^{+-1} for known soils, record canon reps up to height 1e6
for it in range(3):
    new=[]
    for s in frontier:
        for t in list(seen.values()):
            Pt=P(t)
            for g in (Pt,inv(Pt)):
                x=act(g,*s); k=canon(E,*x)
                if k not in seen and max(abs(k[0]),k[1])<10**7: seen[k]=x; new.append(k)
    frontier=new
print('orbit reps found (canon under E):',len(seen))
d=D2(E,m)
print('all d2=0:',all(d(*k)==0 for k in seen if k[1]>0))
print(sorted(seen,key=lambda k:max(abs(k[0]),k[1]))[:12])
# is 285/86 generated from 5/2 alone?
seen2={canon(E,5,2)}; fr=[(5,2)]
for it in range(4):
    nw=[]
    for s in fr:
        for t in list(seen2):
            Pt=P(t)
            for g in (Pt,inv(Pt)):
                k=canon(E,*act(g,*s))
                if k not in seen2 and max(abs(k[0]),k[1])<10**8: seen2.add(k); nw.append(k)
    fr=nw
print('from 5/2 alone, reps:',len(seen2),' contains 285/86:',(285,86) in seen2)
print('--- group <E,P_{5/2}> applied to 5/2 ---')
Pc=P((5,2)); reps=set()
for j in range(-3,4):
    x=(5,2)
    Ej=(1,0,0,1)
    for _ in range(abs(j)): Ej=mul(Ej,E if j>0 else inv(E))
    y=act(Ej,5,2)
    for k in range(-4,5):
        g=(1,0,0,1)
        for _ in range(abs(k)): g=mul(g,Pc if k>0 else inv(Pc))
        z=act(g,*y); reps.add(canon(E,*z))
reps=sorted(reps,key=lambda k:max(abs(k[0]),k[1]))
print(len(reps),reps[:8],' 285/86 in:',(285,86) in reps)
for r in reps[:8]: print(r,cf(*r),'->',cprime(E,28,*r),cf(*cprime(E,28,*r)))
