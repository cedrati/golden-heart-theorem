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
f=sys.argv[1]; m=28
L=[tuple(map(int,l.split())) for l in open(f)]
TW=key_nY(28,L[0][0],L[0][1])
def lev(w):
    Y,n=fromcf(w)
    if (28*Y*Y+786*Y+28)%n: return None
    if key_nY(28,n,Y)!=TW: return 'other'
    z,R=d2num(n,Y,28); return R//(6*n*n)//240
def occ(u,X): return [i for i in range(len(u)-len(X)+1) if u[i:i+len(X)]==X]
blocks=[[1,1,10,1],[10,1,1,1],[1,10,1,1],[1,1,1,10]]
st=collections.Counter(); words=collections.Counter()
for n,Y,d in L:
    if abs(d)>240*400: continue
    u=cf(Y,n); k0=d//240; ok=False; tried=False
    for X in blocks:
      for Z in blocks:
        for i in occ(u,X):
          for j in occ(u,Z):
            if j<i+len(X): continue
            tried=True
            w=u[:i]+X+u[i:j]+Z+u[j:]
            r=lev(w)
            st[('same' if r==k0 else r if r in (None,'other') else 'diff')]+=1
            if r==k0: ok=True
    words[(tried,ok)]+=1
print(st); print(words)
