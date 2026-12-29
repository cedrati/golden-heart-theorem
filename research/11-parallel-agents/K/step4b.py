"""kappa2(Sigma(g)) via le cocycle y : c^2 kappa2 = 2c y21 - 2c(b+c) - (a-d)^2 (demontre, verifie ici), puis structure de c*y21."""
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','O'))
from fastd2 import yword6
from step4_fit import *
import numpy as np
bad=0; rows=[]; ys=[]
for c in range(3,60):
    for a in range(1,c):
        if gcd(a,c)!=1: continue
        d=pow(a,-1,c); b=(a*d-1)//c; g=(a,b,c,d)
        G,Y6=yword6(g); assert G==g
        y21=F(Y6[2],6)
        n,k1,k2=kappa(Sig(g))
        bad+= F(c*c)*k2 != 2*c*y21-2*c*(b+c)-(a-d)**2
        n,k1,k2J=kappa(Jw(g))
        rows.append((a,b,c,d,y21,k2,k2J))
print('formule kappa2(Sigma) via y21 : desaccords',bad,'/',len(rows))
# structure of c*y21: compare with c^2 s3(a,c) etc
X=[];t=[]
for a,b,c,d,y21,k2,k2J in rows:
    X.append([float(x) for x in feats(a,b,c,d)]); t.append(float(c*y21))
X=np.array(X); t=np.array(t)
print('rang features',np.linalg.matrix_rank(X),'/',X.shape[1])
sol,res,rk,sv=np.linalg.lstsq(X,t,rcond=None)
print('residu max c*y21 :',np.abs(X@sol-t).max()); print(dict(zip(names,np.round(sol,6))))
t2=np.array([float(F(r[2]**2)*r[6]) for r in rows])
sol2=np.linalg.lstsq(X,t2,rcond=None)[0]; print('residu max c^2 kappa2(J):',np.abs(X@sol2-t2).max()); print(dict(zip(names,np.round(sol2,6))))
