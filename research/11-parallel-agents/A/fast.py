exec(open('/tmp/agents/A/sev.py').read())
def m2(A,B,P): return ((A[0]*B[0]+A[1]*B[2])%P,(A[0]*B[1]+A[1]*B[3])%P,(A[2]*B[0]+A[3]*B[2])%P,(A[2]*B[1]+A[3]*B[3])%P)
def Tpow(k,u,P):
    ui=pow(u,-1,P)
    if k<0: k=-k; base=(ui,(P-1)%P,0,u)   # T^-1=(u^-1,-1;0,u)
    else: base=(u,1,0,ui)
    R=(1,0,0,1)
    while k:
        if k&1: R=m2(R,base,P)
        base=m2(base,base,P); k>>=1
    return R
def vfast(e,N,u,P):
    a,b,c,d=gmat(e,N); R=(1,0,0,1); S=(0,P-1,1,0)
    while c!=0:
        k=a//c; R=m2(R,Tpow(k,u,P),P); a,b=a-k*c,b-k*d
        R=m2(R,S,P); a,b,c,d=c,d,-a,-b
    if a==-1: R=tuple((-t)%P for t in R); b=-b
    R=m2(R,Tpow(b,u,P),P); return (R[0],R[2])
def places_for(M,xb,x,p,K,sg=(1,-1)):
    P=p**K
    th=hensel_root(xb,p,K,1); thp=hensel_root(x,p,K,1)
    if len(th)!=1 or len(thp)!=1: return None
    ub=sqrt_mod(th[0],p,K,1); ux=sqrt_mod(thp[0],p,K,1); out=[]
    for sgn in sg:
        for uu,kind in ((ub*sgn%P,'xb'),(ux*sgn%P,'x')):
            A=[[ev_dict_mod(M[i][jj],uu,P) for jj in (0,1)] for i in (0,1)]
            out.append((uu,kind,A,hval_mod(xb,uu*uu%P,P)))
    return out
def check_c(c,cp,places,P,ordu):
    data=[]
    for uu,kind,A,xv in places:
        L=mulv(A,vfast(c[0],c[1],uu,P),P); vp=vfast(cp[0],cp[1],uu,P); data.append((uu,L,xv,vp))
    for s in (1,P-1):
        for jj in range(ordu):
            if all(all((L[i]-s*pow(uu,jj,P)*xv*vp[i])%P==0 for i in (0,1)) for uu,L,xv,vp in data): return (s,jj)
    return None
def analyse(m,w,p=7,K=3,j=3,count=1):
    E,N,hs=setup(m,w); M=Mq(E); res={}; P=p**K
    for ixb in (0,1):
        pl=places_for(M,hs[ixb],hs[1-ixb],p,K)
        if pl is None: res[ixb]='roots?'; continue
        npass=0;ntot=0
        for r,c,cp in lifts(E,m,p,j,count):
            ntot+=1
            if check_c(c,cp,pl,P,2*p**K): npass+=1
        res[ixb]=(npass,ntot)
    return res
if __name__=='__main__':
    m=int(sys.argv[1]); K=int(sys.argv[2]); j=int(sys.argv[3])
    for w in sys.argv[4:]: print(w,analyse(m,tuple(map(int,w.split(','))),7,K,j),flush=True)
