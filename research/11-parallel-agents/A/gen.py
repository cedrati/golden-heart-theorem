exec(open('/tmp/agents/A/fast.py').read().split("\nif __name__")[0])
from collections import defaultdict
def uroots(h,p,K):
    hu=pari.subst(h,'q',pari('u')**2)
    try: R=pari.polrootspadic(hu,p,K)
    except Exception as e: return []
    return sorted(set(int(pari("(t,m)->lift(Mod(truncate(t),m))")(t,p**K)) for t in R))
def places_gen(M,xb,x,p,K):
    P=p**K; out=[]
    for h,kind in ((xb,'xb'),(x,'x')):
        for uu in uroots(h,p,K):
            if uu%p==0: continue
            A=[[ev_dict_mod(M[i][jj],uu,P) for jj in (0,1)] for i in (0,1)]
            out.append((uu,kind,A,hval_mod(xb,uu*uu%P,P)))
    return out
def analyse_gen(m,w,p,K,j,count=3):
    E,N,hs=setup(m,w); M=Mq(E); res={}; P=p**K
    for ixb in (0,1):
        pl=places_gen(M,hs[ixb],hs[1-ixb],p,K)
        D=defaultdict(set)
        for r,c,cp in lifts(E,m,p,j,count): D[r].add(check_c(c,cp,pl,P,2*P) is not None)
        res[ixb]=(len(pl),len(D),sum(1 for v in D.values() if True in v),sum(1 for v in D.values() if len(v)==2))
    return res
if __name__=='__main__':
    m=int(sys.argv[1]); p=int(sys.argv[2]); K=int(sys.argv[3]); j=int(sys.argv[4])
    for w in sys.argv[5:]: print(w,analyse_gen(m,tuple(map(int,w.split(','))),p,K,j),flush=True)
