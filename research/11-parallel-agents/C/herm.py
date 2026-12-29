import sys,math,pickle; sys.path.insert(0,'/tmp/agents/C')
from lib import *
def star(a): return a.mirror()
def mstar(A): return [[star(A[j][i]) for j in (0,1)] for i in (0,1)]
D2=DEL*DEL
J=[[-D2,-DEL],[DEL,-D2]]
def Qof(E):
    M=Mof(E); dM=M[0][0]*M[1][1]-M[0][1]*M[1][0]
    Q=mm(mm(mstar(M),J),M)
    return [[Q[i][j]-dM*J[i][j] for j in (0,1)] for i in (0,1)],M
def G(Q,e,N):
    v=vc(e,N); Qv=mv(Q,v)
    return star(v[0])*Qv[0]+star(v[1])*Qv[1]
# check invariance
import random
for g in [gmat(5,7),gmat(-13,4),gmat(29,11)]:
    R=rho(g); X=mm(mm(mstar(R),J),R); print(all((X[i][j]-J[i][j]).iszero() for i in (0,1) for j in (0,1)))
if __name__=='__main__':
    F=pickle.load(open('/tmp/agents/C/fert.pkl','rb'))
    for m,w,E,c,cp in F[100:106]:
        Q,M=Qof(E)
        print(m,w,'G(good)=',G(Q,*c).iszero())
        z=[];n=0
        for N in range(1,60):
            for e in range(-4*N,4*N+1):
                if gcd(e,N)!=1: continue
                n+=1
                if G(Q,e,N).iszero(): z.append((e,N))
        print('   zeros of G among',n,':',z[:20],len(z))
