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
f=sys.argv[1]; TW=None
L=[tuple(map(int,l.split())) for l in open(f)]
n0,Y0,_=L[0]; TW=key_nY(28,n0,Y0)
def lev(w):
    Y,n=fromcf(w)
    if (28*Y*Y+786*Y+28)%n: return None
    if key_nY(28,n,Y)!=TW: return 'other'
    z,R=d2num(n,Y,28); return R//(6*n*n)//240
L=sorted([x for x in L if abs(x[2])<=240*400],key=lambda x:x[0])
stat=collections.Counter(); seenlev=collections.Counter(); found={}
for n,Y,d in L[:int(sys.argv[2])]:
    u=cf(Y,n); k0=d//240; hit=False
    for L1 in range(1,7):
     for i in range(1,len(u)-L1+1):
      for L2 in range(1,7):
       for j in range(i+L1,len(u)-L2+1):
        w=u[:i+L1]+u[i:j+L2]+u[j:]   # duplicate u[i:i+L1] and u[j:j+L2]
        r=lev(w)
        if r is None: continue
        if r=='other': stat['other class']+=1; continue
        stat['same' if r==k0 else 'diff']+=1
        if r==k0 and not hit: hit=True; found[(n,Y)]=(k0,u,i,L1,j,L2)
    seenlev[hit]+=1
print(stat, 'words with a pumping family:',seenlev)
for key,v in list(found.items())[:8]: print(key,v)
