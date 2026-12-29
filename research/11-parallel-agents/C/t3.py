import sys; sys.path.insert(0,'/tmp/agents/C')
from height import *
for w,c in [((1,4,8,3,5),(6,5)),((1,1,1,1,5,5,5),(5,3)),((1,1,3,3,6,1,2),(456,269))]:
    E=Eof(w); Mp,F=halves_of(E)
    for X in F:
        r=kernel_gen(Mp,X)
        if isinstance(r,str): print(w,X,r); continue
        rts,lh0=r
        print(w,'deg',sp.degree(X,q),'logH0=%.6f'%lh0,'logH(good)=%.6f'%logH(c,rts))
