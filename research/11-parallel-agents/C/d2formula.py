import sys,math; sys.path.insert(0,'/tmp/agents/C')
from fractions import Fraction as Fr
from lib import Eof,gmat,cprime,im,W
from jet2 import d2 as d2jet, Mj
def mmF(A,B): return [[A[i][0]*B[0][j]+A[i][1]*B[1][j] for j in (0,1)] for i in (0,1)]
def addF(A,B): return [[A[i][j]+B[i][j] for j in (0,1)] for i in (0,1)]
def tomat(g): return [[g[0],g[1]],[g[2],g[3]]]
yT=[[Fr(1,2),Fr(1)],[Fr(1),Fr(1,2)]]
Tm=[[1,1],[0,1]]; Tinv=[[1,-1],[0,1]]; Sm=[[0,-1],[1,0]]; Z=[[0,0],[0,0]]
def yword(g):
    """returns (matrix, y) for g via Euclid word rho(g)=prod T^q S ... T^k"""
    G=[[1,0],[0,1]]; Y=Z
    def mulT(G,Y,k):
        for _ in range(abs(k)):
            if k>0: Y=addF(mmF(Y,Tm),mmF(G,yT)); G=mmF(G,Tm)
            else:
                yTi=[[-x for x in r] for r in mmF(mmF(Tinv,yT),Tinv)]
                Y=addF(mmF(Y,Tinv),mmF(G,yTi)); G=mmF(G,Tinv)
        return G,Y
    while g[2]:
        q=g[0]//g[2]; G,Y=mulT(G,Y,q); Y=mmF(Y,Sm); G=mmF(G,Sm); g=im((0,1,-1,0),im((1,-q,0,1),g))
    if g[0]<0: G=[[-x for x in r] for r in G]; Y=[[-x for x in r] for r in Y]; g=tuple(-x for x in g)
    G,Y=mulT(G,Y,g[1])
    return G,Y
def det(v,w): return v[0]*w[1]-v[1]*w[0]
def col(X,j): return (X[0][j],X[1][j])
def mv(X,v): return (X[0][0]*v[0]+X[0][1]*v[1],X[1][0]*v[0]+X[1][1]*v[1])
def d2form(E,m,e,N):
    A=[[E[0]-1,E[1]],[E[2],E[3]-1]]
    a,b=E[0]*e-e+E[1]*N, E[2]*e+(E[3]-1)*N; a//=m; b//=m
    g=gmat(e,N); gp=gmat(a,b) if b>0 or (b==0 and a>0) else tuple(-x for x in gmat(-a,-b))
    G,Yg=yword(g); Gp,Ygp=yword(gp); h=im(E,W); H,Yh=yword(h)
    f=col(G,0); f2=col(G,1); fp=col(Gp,0); f2p=col(Gp,1)
    assert fp==(a,b)
    alpha=det(mv(A,f2),f2p)
    t=alpha+det(mv(A,col(Yg,0)),fp)+m*det(fp,col(Ygp,0))+det(mv(mmF(Yh,tomat(W)),f),fp)+2*det(f,fp)
    return t
w=(1,9,11,2,2); E=Eof(w); M=Mj(E)
for c in [(-13,5),(-1,9),(-23,11),(5,11),(17,15),(53,27)]:
    print(c,d2jet(E,28,M,*c)[0],d2form(E,28,*c))
