import sys,collections
sys.path.insert(0,'../S2')
from s2lib import d2num
from s2classes import key_nY
def cf(a,b):
    out=[]
    while b:
        q=a//b; out.append(q); a,b=b,a-q*b
    return out
def fromcf(w):
    p,q,pp,qq=1,0,0,1
    for a in w: p,pp=a*p+pp,p; q,qq=a*q+qq,q
    return p,q
TW=key_nY(28,36431,25641)
def lev(w):
    Y,n=fromcf(w)
    if (28*Y*Y+786*Y+28)%n: return None
    if key_nY(28,n,Y)!=TW: return 'other'
    z,R=d2num(n,Y,28); return R/(6*n*n)/240
L=[tuple(map(int,l.split())) for l in open('../S2/small_1-9-11-2-2_100000000000.txt')]
L=sorted([x for x in L if abs(x[2])<=240*60])[:40]
stat=collections.Counter(); blocks=collections.Counter()
for n,Y,d in L[:25]:
    u=cf(Y,n); k0=d/240
    for Lx in range(1,7):
      for i in range(1,len(u)-Lx+1):
        X=u[i:i+Lx]
        for j in range(i+Lx,len(u)+1):
            w=u[:j]+X+u[j:]   # duplicate block X at position j (left copy stays)
            w=u[:i]+X+u[i:j]+X+u[j:]
            r=lev(w)
            if r is None: continue
            if r=='other': stat['other class']+=1; continue
            stat['same' if r==k0 else 'diff']+=1
            if r==k0: blocks[tuple(X)]+=1
print(stat); print(blocks.most_common(30))
