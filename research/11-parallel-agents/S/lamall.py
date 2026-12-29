exec(open('/tmp/agents/S/lam.py').read().split("if __name__")[0])
import pickle
idx=[l.rstrip('\n').split('\t') for l in open('/tmp/agents/S/idx.txt')]
sols={}
for l in open('/tmp/agents/S/sols.txt'):
    t=l.split()
    if t[0]=='S': sols.setdefault(int(t[1]),[]).append((int(t[2]),int(t[3])))
from collections import Counter
for i in range(2,168):
    E=ast.literal_eval(idx[i][4]); m=int(idx[i][1])
    S=sorted(sols.get(i,[]),key=lambda z:z[1])[:150]
    C=Counter(); first={}
    for c in S:
        L=lam(E,m,c); C[L]+=1; first.setdefault(L,c)
    # pair mirror
    keys=list(C)
    print(i,m,idx[i][2],idx[i][3],len(S),'nlam',len(C),'deg',[len(k)-1 if isinstance(k,tuple) else k for k in keys],[first[k] for k in keys],flush=True)
