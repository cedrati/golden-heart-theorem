from sympy import Matrix, eye, diag
import sys; sys.path.insert(0,'../S2')
def M(w):
    R=eye(2)
    for a in w: R=R*Matrix([[a,1],[1,0]])
    return R
def gam(w):
    R=M(w); return R*diag(1,R.det())
def cf(a,b):
    out=[]
    while b:
        q=a//b; out.append(q); a,b=b,a-q*b
    return out
B=[10,1,1,1]
f=lambda j:[0,1,2,2,1,1,1]+B*j+[10,1,4]+B*j+[7,1,2]
Xs=[]
for j in range(4):
    gb=gam(f(j)); Y,n=gb[0,0],gb[1,0]
    ga=gam(cf(Y+28,n)); X=ga*gb.inv(); Xs.append(X)
    print(j,X.T.tolist(), X.trace(), X.det(), X[1,0]/(-28*n))
for j in range(3):
    # find K with X_{j+1} K = K X_j ?
    import itertools
    print('ratio', (Xs[j+1]*Xs[j].inv()).tolist())
