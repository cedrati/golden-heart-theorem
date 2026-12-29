import sys, itertools, pickle
from phlib import *
import sympy as sp
J3=int(sys.argv[1]) if len(sys.argv)>1 else 3
data=[]
for c in range(3,34):
    for a in range(1,c):
        if gcd(a,c)!=1: continue
        kS,kJ,_,_=kap(a,c,J3)
        S={ (j,k):Sjk(j,k,a,c) for j in range(1,5) for k in range(1,5) if j+k in (2,4,5) }
        data.append((a,c,kS[J3],kJ[J3],S))
pickle.dump(data,open('data_k%d.pkl'%J3,'wb'))
def fit(target_idx,names,feats,train,test):
    X=sp.Matrix([[f(d) for f in feats] for d in train]); y=sp.Matrix([d[target_idx] for d in train])
    sol=X.solve_least_squares(y) if X.rows>X.cols else None
    res=X*sol-y
    ok=all(r==0 for r in res)
    bad=sum(1 for d in test if sum(s*f(d) for s,f in zip(sol,feats))!=d[target_idx])
    return ok,bad,sol
