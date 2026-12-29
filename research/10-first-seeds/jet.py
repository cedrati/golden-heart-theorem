import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
"""Test in A = (Z/N)[e]/(e^k), u = 1+e.  Need g in SL2Z, c = g.inf, c' = R c, vectors v=rho(g)e1, v'=rho(g')e1 with
M v = +- u^j xbar v'.  Pairs are orbits of Gamma_R as in ff.py."""
exec(open(_os.path.join(RES,'10-first-seeds/ff.py')).read().split("\nif __name__")[0])
t_=open(_os.path.join(RES,'10-first-seeds/halves.py')).read(); exec("def info(m,E):"+t_.split("def info(m,E):")[1].split("\nG=[]")[0])
import sys,time
class Ring:
    def __init__(s,N,k): s.N=N; s.k=k
    def mul(s,a,b):
        r=[0]*s.k
        for i,x in enumerate(a):
            if x:
                for j in range(s.k-i): r[i+j]=(r[i+j]+x*b[j])%s.N
        return tuple(r)
    def add(s,a,b): return tuple((x+y)%s.N for x,y in zip(a,b))
    def neg(s,a): return tuple(-x%s.N for x in a)
    def c(s,n): return tuple([n%s.N]+[0]*(s.k-1))
def setup(N,k):
    A=Ring(N,k); u=tuple([1,1]+[0]*(k-2))[:k] if k>1 else (1,)
    ui=tuple((-1)**i % N for i in range(k))
    pw={0:A.c(1)}
    def P(n):
        if n not in pw:
            pw[n]=A.mul(P(n-1),u) if n>0 else A.mul(P(n+1),ui)
        return pw[n]
    def ev(d):
        r=A.c(0)
        for e,v in d.items(): r=A.add(r,A.mul(A.c(v),P(e)))
        return r
    return A,P,ev
def mat(A,ev,L): return [[ev(L[i][j]) for j in (0,1)] for i in (0,1)]
def mv(A,X,v): return (A.add(A.mul(X[0][0],v[0]),A.mul(X[0][1],v[1])),A.add(A.mul(X[1][0],v[0]),A.mul(X[1][1],v[1])))
def test(E,m,N,k,G=None,xchoice=None):
    A,P,ev=setup(N,k)
    reps,gens,conj=G or gammaR(E,m)
    cache={}
    def R(g):
        if g not in cache: cache[g]=mat(A,ev,Q.rho(g))
        return cache[g]
    H=[(R(g),R(conj(g))) for g in gens]
    Rm=(E[0]-1,E[1],E[2],E[3]-1); e1=(A.c(1),A.c(0))
    starts=set()
    for r in reps:
        p=Rm[0]*r[0]+Rm[1]*r[2]; q=Rm[2]*r[0]+Rm[3]*r[2]; g_=gcd(p,q); p//=g_; q//=g_
        if q<0: p,q=-p,-q
        if q==0: kk=(p,0,0,p)
        elif q==1: kk=(p,-1,1,0)
        else: y=pow(p%q,-1,q); kk=(p,(p*y-1)//q,q,y)
        starts.add((mv(A,R(r),e1),mv(A,R(kk),e1)))
    seen=set(starts); Qu=list(starts)
    while Qu:
        a,b=Qu.pop()
        for X,Y in H:
            n=(mv(A,X,a),mv(A,Y,b))
            if n not in seen: seen.add(n); Qu.append(n)
    Mm=mat(A,ev,Mq(E))
    xs=[]
    for x in halves(info(m,E)):
        lx=x[::-1]
        for sh in range(-len(lx),len(lx)+1):
            xs.append(ev({i+sh:v for i,v in enumerate(lx) if v}))
    xs=set(xs)|{A.neg(z) for z in xs}
    # x-bar up to u^j and sign: include all shifts already; mirror: the other half is in halves too
    for a,b in seen:
        w=mv(A,Mm,a)
        for z in xs:
            if w==(A.mul(z,b[0]),A.mul(z,b[1])): return True,len(seen)
    return False,len(seen)
if __name__=='__main__':
    L=[x.rstrip('\n').split('\t') for x in open(_os.path.join(RES,'10-first-seeds/classes.tsv')) if not x.startswith('#')][1:]
    which=sys.argv[1]; params=[tuple(map(int,p.split('/'))) for p in sys.argv[2].split(',')]
    if which=='open': sel=[(int(m),tuple(map(int,w.split())),s,r) for m,w,s,r in L if s=='OPEN']
    elif which=='ideal': sel=[(int(m),tuple(map(int,w.split())),s,r) for m,w,s,r in L if r=='ideal']
    elif which=='gives28': sel=[(int(m),tuple(map(int,w.split())),s,r) for m,w,s,r in L if s=='GIVES' and m=='28']
    else: sel=[(int(m),tuple(map(int,w.split())),s,r) for m,w,s,r in L if s=='GIVES']
    for m,w,s,r in sel:
        E=Eof(w); G=gammaR(E,m); out=[]
        for N,k in params:
            t=time.time(); ok,n=test(E,m,N,k,G); out.append(('%d/%d'%(N,k),'ok' if ok else 'BLOQUE',n,round(time.time()-t)))
        print(s,r,m,w,out,flush=True)
