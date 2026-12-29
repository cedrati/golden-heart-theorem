import sys,pickle; sys.path.insert(0,'/tmp/agents/C')
from height import *
from tree import walk
w=(1,4,8,3,5); E=Eof(w); Mp,F=halves_of(E)
rts,lh0=kernel_gen(Mp,F[0])
L=[]
walk(rts,40,lambda c,lh,G: L.append((lh,c)))
L.sort(); print('logH0',lh0); print(L[:8])
for lh,c in L[:5]: print(c,logH(c,rts))
