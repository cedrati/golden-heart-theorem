exec(open('/tmp/agents/A/gen.py').read().split("\nif __name__")[0])
def Tq(k,t,P):
    ti=pow(t,-1,P)
    base=(t,t,0,1) if k>=0 else (ti,P-1,0,1)
    k=abs(k); R=(1,0,0,1)
    while k:
        if k&1: R=m2(R,base,P)
        base=m2(base,base,P); k>>=1
    return R
def wq(e,N,t,P):
    a,b,c,d=gmat(e,N); R=(1,0,0,1); S=(0,(-t)%P,1,0)
    while c!=0:
        k=a//c; R=m2(R,Tq(k,t,P),P); a,b=a-k*c,b-k*d
        R=m2(R,S,P); a,b,c,d=c,d,-a,-b
    if a==-1: b=-b
    R=m2(R,Tq(b,t,P),P); return (R[0],R[2])
def troots(h,p,K):
    R=pari.polrootspadic(h,p,K)
    return sorted(set(int(pari("(t,m)->lift(Mod(truncate(t),m))")(t,p**K)) for t in R))
def qplaces(N,xb,x,p,K):
    P=p**K; out=[]
    for h,kind in ((xb,'xb'),(x,'x')):
        for t in troots(h,p,K):
            A=[[int(pari.lift(pari.subst(N[i][jj],'q',pari.Mod(t,P)))) for jj in (0,1)] for i in (0,1)]
            out.append((t,kind,A,hval_mod(xb,t,P)))
    return out
def qcheck(c,cp,pl,P,ordt):
    data=[]
    for t,kind,A,xv in pl:
        data.append((t,mulv(A,wq(c[0],c[1],t,P),P),xv,wq(cp[0],cp[1],t,P)))
    for s in (1,P-1):
        for jj in range(ordt):
            if all(all((L[i]-s*pow(t,jj,P)*xv*vp[i])%P==0 for i in (0,1)) for t,L,xv,vp in data): return (s,jj)
    return None
def qanalyse(m,w,p,K,j,count=3,ixbs=(0,1)):
    E,N,hs=setup(m,w); res={}; P=p**K
    for ixb in ixbs:
        pl=qplaces(N,hs[ixb],hs[1-ixb],p,K)
        D=defaultdict(set)
        for r,c,cp in lifts(E,m,p,j,count): D[r].add(qcheck(c,cp,pl,P,P) is not None)
        res[ixb]=(len(pl),len(D),sum(1 for v in D.values() if True in v),sum(1 for v in D.values() if len(v)==2))
    return res
if __name__=='__main__':
    m=int(sys.argv[1]); p=int(sys.argv[2]); K=int(sys.argv[3]); j=int(sys.argv[4])
    for w in sys.argv[5:]: print(w,qanalyse(m,tuple(map(int,w.split(','))),p,K,j),flush=True)
