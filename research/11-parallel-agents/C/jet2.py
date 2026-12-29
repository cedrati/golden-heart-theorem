import sys; sys.path.insert(0,'/tmp/agents/C')
from lib import Eof,gmat,cprime,cf,readtsv,BASE,im
from math import gcd
K=3
def jm(a,b):
    r=[0]*K
    for i in range(K):
        if a[i]:
            for j in range(K-i): r[i+j]+=a[i]*b[j]
    return r
def ja(a,b): return [x+y for x,y in zip(a,b)]
def jn(a): return [-x for x in a]
def upow(k):
    # (1+e)^k mod e^K, k integer (binomial generalized)
    r=[1]; c=1
    for i in range(1,K):
        c=c*(k-i+1)//1; r.append(0)
    # generalized binomial coefficients
    out=[1]
    num=1; den=1
    for i in range(1,K):
        num*= (k-i+1); den*=i; out.append(num//den if num%den==0 else None)
    return out
def qint(k):
    # [k] = (u^k-u^-k)/(u-u^-1), compute as sum_{j} u^{k-1-2j}
    if k==0: return [0]*K
    sg=1
    if k<0: k=-k; sg=-1
    r=[0]*K
    for j in range(k):
        p=upow(k-1-2*j); r=ja(r,p)
    return r if sg>0 else jn(r)
# faster qint: closed form coefficients: sum_j binom(n_j,i) ; do polynomial sum formula
from functools import lru_cache
@lru_cache(None)
def qint_fast(k):
    if k==0: return (0,)*K
    sg=1
    if k<0: k=-k; sg=-1
    # sum_{j=0}^{k-1} binom(k-1-2j, i) for i<K
    out=[]
    for i in range(K):
        s=0
        for j in range(k): s+=gbin(k-1-2*j,i)
        out.append(sg*s)
    return tuple(out)
def gbin(n,i):
    num=1
    for t in range(i): num*=(n-t)
    f=1
    for t in range(1,i+1): f*=t
    return num//f
@lru_cache(None)
def Tj(k): return ((tuple(gbin(k,i) for i in range(K)), qint_fast(k)),((0,)*K, tuple(gbin(-k,i) for i in range(K))))
ONE=(1,)+(0,)*(K-1); ZER=(0,)*K
Sj=((ZER,tuple(jn(ONE))),(ONE,ZER))
def mmj(A,B): return tuple(tuple(tuple(ja(jm(A[i][0],B[0][j]),jm(A[i][1],B[1][j]))) for j in (0,1)) for i in (0,1))
def rhoj(g):
    R=((ONE,ZER),(ZER,ONE))
    while g[2]:
        q=g[0]//g[2]; R=mmj(mmj(R,Tj(q)),Sj); g=im((0,1,-1,0),im((1,-q,0,1),g))
    if g[0]<0: R=tuple(tuple(tuple(jn(x)) for x in r) for r in R); g=tuple(-x for x in g)
    return mmj(R,Tj(g[1]))
def Mj(E):
    h=im(E,(0,1,1,0))
    # delta = u - 1/u
    d=ja(upow(1),jn(upow(-1)))
    K0=((tuple(d),ONE),(ONE,tuple(jn(d))))
    R=mmj(rhoj(h),K0); R=[list(r) for r in R]
    R[0][0]=tuple(ja(R[0][0],jn(ONE))); R[1][1]=tuple(ja(R[1][1],jn(ONE)))
    return R
def d2(E,m,M,e,N):
    cp=cprime(E,m,e,N)
    if cp is None: return None,None
    R=rhoj(gmat(e,N)); v=(R[0][0],R[1][0]); R2=rhoj(gmat(*cp)); w=(R2[0][0],R2[1][0])
    Mv=(ja(jm(M[0][0],v[0]),jm(M[0][1],v[1])),ja(jm(M[1][0],v[0]),jm(M[1][1],v[1])))
    D=ja(jm(Mv[0],w[1]),jn(jm(Mv[1],w[0])))
    assert D[0]==0 and D[1]==0
    return D[2],cp
