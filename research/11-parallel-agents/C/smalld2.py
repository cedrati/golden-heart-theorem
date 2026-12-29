import sys,math; sys.path.insert(0,'/tmp/agents/C')
from jet2 import *
from scan2 import scan
from collections import Counter
w=tuple(map(int,sys.argv[1].split())); NM=int(sys.argv[2]); E=Eof(w); m=math.isqrt(-E[0]-E[3])
C=Counter(); ex={}
def cb(e,N,cp,v):
    k=abs(v)//240 if v%240==0 else ('nd',v)
    if isinstance(k,int) and k<=60: C[k]+=1; ex.setdefault(k,(e,N))
    if not isinstance(k,int): C['nondiv']+=1
scan(E,m,NM,4,cb)
print(w,NM,sorted(C.items(),key=str)); print({k:ex[k] for k in sorted(ex)[:15]})
