"""Enumeration exhaustive et dedupliquee des E-orbites admissibles (jumelles (1,9,11,2,2), m=28).
Representant canonique d'une orbite : le point minimisant (h, N, e), h = max(|e|, N), N > 0 (normalisation).
Toute orbite de representant canonique de hauteur <= X est trouvee : on parcourt TOUS les c admissibles
avec N <= X, |e| <= X, et on garde ceux qui sont leur propre representant canonique.
Usage: python3 scan.py X worker nworkers  -> scan_X_w.pkl"""
import sys, math, pickle, numpy as np
from fastd2 import D2
E=(-575,-232,-518,-209); m=28
Ei=(209,-232,-518,575)   # E^-1 (det E = -1)
A=(E[0]-1,E[1],E[2],E[3]-1)
d2=D2(E,m)
def act(M,e,N):
    a,b=M[0]*e+M[1]*N,M[2]*e+M[3]*N
    if b<0 or (b==0 and a<0): a,b=-a,-b
    return a,b
def key(c): return (max(abs(c[0]),c[1]),c[1],c[0])
def is_canon(e,N):
    k0=key((e,N))
    for M in (E,Ei):
        x=(e,N)
        for _ in range(3):          # la hauteur est multipliee par ~784 par pas : 3 pas suffisent largement
            x=act(M,*x)
            if key(x)<k0: return False
    return True
if __name__=='__main__':
    X,w,nw=map(int,sys.argv[1:4])
    small=[]; allN=[]; allh=[]; allabs=[]; allQ=[]
    for N in range(1+w,X+1,nw):
        rs=[r for r in range(14) if (A[0]*r+A[1]*N)%m==0 and (A[2]*r+A[3]*N)%m==0]
        for r in rs:
          e0=-X+((r+X)%14)
          for e in range(e0,X+1,14):
            p=A[0]*e+A[1]*N
            q=A[2]*e+A[3]*N
            assert p%m==0 and q%m==0
            if math.gcd(p,q)!=m or math.gcd(e,N)!=1: continue
            if not is_canon(e,N): continue
            v=d2(e,N)
            Qn=(e*(E[2]*e+E[3]*N)-N*(E[0]*e+E[1]*N))//m
            allN.append(N); allh.append(max(abs(e),N)); allabs.append(float(abs(v))); allQ.append(Qn)
            if abs(v)<=240*400: small.append((abs(v),v,e,N,Qn))
    pickle.dump(dict(small=small,N=np.array(allN),h=np.array(allh),absd2=np.array(allabs),Q=np.array(allQ,dtype=object)),open('scan_%d_%d.pkl'%(X,w),'wb'))
    print('done',len(allN),len(small))
