import sys,math,pickle; sys.path.insert(0,'/tmp/agents/C')
from jet2 import *
from scan2 import scan
from functools import reduce
w=tuple(map(int,sys.argv[1].split())); NM=int(sys.argv[2]); B=int(sys.argv[3]); E=Eof(w); m=math.isqrt(-E[0]-E[3])
allv=[]; 
scan(E,m,NM,4,lambda e,N,cp,v: allv.append((v,e,N,cp)))
g=reduce(math.gcd,[v for v,*_ in allv]); 
S={}
for v,e,N,cp in allv:
    k=v//g
    if abs(k)<=B: S.setdefault(k,[]).append((e,N))
print(w,'gcd',g,'n',len(allv)); print(sorted(S)); print({k:S[k][:3] for k in sorted(S)})
pickle.dump((g,allv),open('/tmp/agents/C/vals_%s_%d.pkl'%('_'.join(map(str,w)),NM),'wb'))
