# exact Laurent polynomial computation of lambda_c with M v_c = lambda v_{Rc}
import ast,sys
from math import gcd
from collections import defaultdict
def padd(a,b,s=1):
    r=defaultdict(int,a)
    for k,v in b.items(): r[k]+=s*v
    return {k:v for k,v in r.items() if v}
def pmul(a,b):
    r=defaultdict(int)
    for i,x in a.items():
        for j,y in b.items(): r[i+j]+=x*y
    return {k:v for k,v in r.items() if v}
def mm(A,B): return [padd(pmul(A[0],B[0]),pmul(A[1],B[2])),padd(pmul(A[0],B[1]),pmul(A[1],B[3])),padd(pmul(A[2],B[0]),pmul(A[3],B[2])),padd(pmul(A[2],B[1]),pmul(A[3],B[3]))]
ONE={0:1}; Z={}
def qint(k): # [k] = (u^k-u^-k)/(u-u^-1)
    if k==0: return {}
    s=1 if k>0 else -1; k=abs(k)
    return {e:s for e in range(-(k-1),k,2)}
def Tp(k): return [{k:1},qint(k),{},{-k:1}]
Sm=[{},{0:-1},{0:1},{}]
def rho(g):
    a,b,c,d=g; R=[ONE,{},{},ONE]
    while c!=0:
        q=a//c; R=mm(R,mm(Tp(q),Sm)); a,b,c,d=c,d,-(a-q*c),-(b-q*d)
    if a==-1: R=[{k:-v for k,v in x.items()} for x in R]; b=-b
    return mm(R,Tp(b))
K0=[{1:1,-1:-1},ONE,ONE,{1:-1,-1:1}]
def imul(A,B): return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
W=(0,1,1,0)
def Mof(E):
    X=mm(rho(imul(E,W)),K0); X[0]=padd(X[0],ONE,-1); X[3]=padd(X[3],ONE,-1); return X
def egcd(a,b):
    if b==0: return (a,1,0) if a>=0 else (-a,-1,0)
    g,x,y=egcd(b,a%b); return g,y,x-(a//b)*y
def vec(e,N):
    g,x,y=egcd(e,N); R=rho((e,-y,N,x)); return (R[0],R[2])
def pdiv(a,b):
    # exact division of Laurent polys a/b, returns None if not exact
    if not a: return {}
    a=dict(a); q={}
    bt=max(b); bc=b[bt]; bl=min(b)
    while a:
        at=max(a)
        if at-bt < min(a)-bl - 0 and False: return None
        c=a[at]
        if c%bc: return None
        k=at-bt; q[k]=c//bc
        a=padd(a,pmul({k:c//bc},b),-1)
        if a and max(a)-bt < min(a)-bl: return None
        if len(q)>5000: return None
    return q
def normu(p):
    if not p: return ()
    lo=min(p); hi=max(p); t=tuple(p.get(k,0) for k in range(lo,hi+1))
    if t[-1]<0: t=tuple(-x for x in t)
    return t
def lam(E,m,c):
    M=Mof(E); e,N=c
    p=(E[0]-1)*e+E[1]*N; q=E[2]*e+(E[3]-1)*N; p//=m; q//=m
    if q<0 or (q==0 and p<0): p,q=-p,-q
    v=vec(e,N); w=vec(p,q)
    Mv=(padd(pmul(M[0],v[0]),pmul(M[1],v[1])),padd(pmul(M[2],v[0]),pmul(M[3],v[1])))
    i=0 if w[0] else 1
    l=pdiv(Mv[i],w[i])
    if l is None: return None
    # check other coordinate
    if padd(Mv[1-i],pmul(l,w[1-i]),-1): return 'NOTSOL'
    return normu(l)
if __name__=='__main__':
    idx=[l.rstrip('\n').split('\t') for l in open('/tmp/agents/S/idx.txt')]
    fn=sys.argv[1]; i=int(sys.argv[2]); lim=int(sys.argv[3])
    E=ast.literal_eval(idx[i][4]); m=int(idx[i][1])
    from collections import Counter
    C=Counter(); ex={}
    for l in open(fn):
        t=l.split()
        if t[0]=='S' and int(t[1])==i and int(t[3])<=lim:
            c=(int(t[2]),int(t[3])); L=lam(E,m,c); C[L]+=1; ex.setdefault(L,[]).append(c)
    for L,n in C.most_common(): print(n,L,ex[L][:6])
