import sys,pickle; sys.path.insert(0,'/tmp/agents/C')
from height import *
from tree import walk
import warnings; warnings.filterwarnings('ignore')
w=tuple(map(int,sys.argv[1].split())); NM=int(sys.argv[2]); E=Eof(w); Mp,F=halves_of(E)
for X in F:
    r=kernel_gen(Mp,X); rts,lh0=r
    bins={}
    def cb(c,lh,G):
        b=int(math.log2(max(c[1],1)))
        if b not in bins or lh<bins[b][0]: bins[b]=(lh,c)
    walk(rts,NM,cb)
    print(w,'deg',sp.degree(X,q),'logH0=%.3f'%lh0,'min logH par tranche log2(N):',[(b,round(bins[b][0],2),bins[b][1]) for b in sorted(bins)])
