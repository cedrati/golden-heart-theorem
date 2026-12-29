exec(open('/tmp/agents/A/sev.py').read())
p=7; K=3; P=p**K
def analyse(m,w,j=3,count=1,verbose=True):
    E,N,hs=setup(m,w); M=Mq(E); res={}
    for ixb in (0,1):
        xb=hs[ixb]; x=hs[1-ixb]
        try:
            th=[t for t in hensel_root(xb,p,K,1)]; thp=[t for t in hensel_root(x,p,K,1)]
        except Exception as e:
            res[ixb]='hensel err '+str(e)[:50]; continue
        if len(th)!=1 or len(thp)!=1: res[ixb]=('roots',th,thp); continue
        ub=sqrt_mod(th[0],p,K,1); ux=sqrt_mod(thp[0],p,K,1)
        places=[]
        for sgn in (1,-1):
            for uu,kind in ((ub*sgn%P,'xb'),(ux*sgn%P,'x')):
                A=[[ev_dict_mod(M[i][jj],uu,P) for jj in (0,1)] for i in (0,1)]
                xv=hval_mod(xb,uu*uu%P,P)
                places.append((uu,kind,A,xv))
        npass=0;ntot=0
        for r,c,cp in lifts(E,m,p,j,count):
            ntot+=1; okj=[]
            for s in (1,-1):
                for jj in range(0,2*P):
                    good=True
                    for uu,kind,A,xv in places:
                        L=mulv(A,vcu(c[0],c[1],uu,P),P); vp=vcu(cp[0],cp[1],uu,P)
                        eps=s*(pow(uu,jj,P) if jj>=0 else pow(pow(uu,-1,P),-jj,P))*xv%P
                        if any((L[i]-eps*vp[i])%P for i in (0,1)): good=False;break
                    if good: okj.append((s,jj)); break
                if okj: break
            if okj: npass+=1
        res[ixb]=(npass,ntot)
    return res
if __name__=='__main__':
    m=int(sys.argv[1]); j=int(sys.argv[2])
    for w in sys.argv[3:]: print(w,analyse(m,tuple(map(int,w.split(','))),j),flush=True)
