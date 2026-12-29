"""Recherche de sols (hauteur max(|e|,N) <= H), test exact D_c = 0, distance de Farey exacte a la bande."""
import sys,os,math,time
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import numpy as np
from lines import *
def search(w,H):
    E=Eof(w); m=mval(E); d=D2(E,m); S=Strip(E); M=Mof(E)
    A=(E[0]-1,E[1],E[2],E[3]-1)
    es=np.arange(-H,H+1,dtype=np.int64)
    sols=[]
    for N in range(1,H+1):
        p=(A[0]*es+A[1]*N)%m; q=(A[2]*es+A[3]*N)%m
        for e in es[(p==0)&(q==0)]:
            e=int(e)
            if math.gcd(e,N)!=1 or not adm(E,m,e,N): continue
            if d(e,N)==0:
                D,_=Dc(E,m,M,e,N)
                dd,_=fdist(S,(e,N))
                sols.append(((e,N),D.iszero(),dd))
    return sols
if __name__=='__main__':
    H=int(sys.argv[1])
    for a in sys.argv[2:]:
        w=tuple(map(int,a.split(','))); t=time.time()
        so=search(w,H)
        ds=sorted(set(x[2] for x in so if x[1]))
        hist={}
        for x in so:
            if x[1]: hist[x[2]]=hist.get(x[2],0)+1
        best=sorted([x for x in so if x[1]],key=lambda x:(x[2],max(abs(x[0][0]),x[0][1])))[:3]
        print(' '.join(map(str,w)),'H=%d'%H,'zeros',len(so),'non-sols',sum(1 for x in so if not x[1]),'hist dist',dict(sorted(hist.items())),'best',best,'t=%.0f'%(time.time()-t),flush=True)
