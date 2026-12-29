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
f=sys.argv[1]; NW=int(sys.argv[2])
L=[tuple(map(int,l.split())) for l in open(f)]
TW=key_nY(28,L[0][0],L[0][1])
L=sorted([x for x in L if abs(x[2])<=240*400],key=lambda x:x[0])
st=collections.Counter(); blocks=collections.Counter(); diffex=[]
for n,Y,d in L[:NW]:
    u=cf(Y,n); k0=d//240; N=len(u)
    for L1 in range(2,6):
      for a in range(1,N-L1+1):
        X=u[a:a+L1]
        for L2 in range(2,6):
          for b in range(1,N-L2+1):
            Z=u[b:b+L2]
            for j in range(a+1,N+1):
              w=u[:a]+X+u[a:j]+Z+u[j:]
              Yw,nw=fromcf(w)
              if (28*Yw*Yw+786*Yw+28)%nw: continue
              if key_nY(28,nw,Yw)!=TW: st['other class']+=1; continue
              z,R=d2num(nw,Yw,28); r=R//(6*nw*nw)//240
              if r==k0: st['same']+=1; blocks[(tuple(X),tuple(Z))]+=1
              else: st['diff']+=1; diffex.append((n,Y,k0,X,Z,r))
print(st); print(blocks.most_common(20)); print(diffex[:10])
