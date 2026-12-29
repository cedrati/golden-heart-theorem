import sys,math; sys.path.insert(0,'/tmp/agents/C')
from jet2 import *
from scan2 import scan
w=tuple(map(int,sys.argv[1].split())); E=Eof(w); m=math.isqrt(-E[0]-E[3])
NM=int(sys.argv[2]); L=[]
scan(E,m,NM,int(sys.argv[3]),lambda e,N,cp,v: L.append((e/N,N,v,e)) if N>NM*0.8 else None)
L.sort()
for x,N,v,e in L[::max(1,len(L)//60)]: print('%.4f %4d %12d %10.3f  %s'%(x,N,v,v/N**2/240, cf(e,N)))
