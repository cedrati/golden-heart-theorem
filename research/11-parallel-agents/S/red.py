exec(open('/tmp/agents/S/uf.py').read().split("for i in map")[0])
def reduce_info(i):
    E=ast.literal_eval(idx[i][4]); S=sorted(sols.get(i,[]),key=lambda v:(v[1],v[0])); Sset=set(S)
    Ei=inv(E)
    irr=[]; steps={}
    for c in S:
        e,N=c; best=None
        for A,nm in ((E,'E'),(Ei,'E-')):
            d=act(A,c)
            if d[1]<N and d in Sset: best=(d,nm); break
        if best is None:
            for c2 in S:
                if c2[1]>=N: break
                e2,N2=c2; D=e*N2-N*e2
                if D==0: continue
                # image (e,N)+t*(e2,N2) with t multiple of D (P^k: t=-kD) -> denominators N+t N2
                for t in ((-N//(D*N2))*D if False else None,):
                    pass
                # choose k s.t. |N - k*D*N2| minimal
                step=abs(D)*N2
                r=N%step; 
                for Nn in (r, r-step):
                    k=(N-Nn)//(D*N2)
                    if k==0: continue
                    d=(e-k*D*e2, N-k*D*N2)
                    if d[1]<0: d=(-d[0],-d[1])
                    if d[1]<N and d in Sset: best=(d,('P',c2,k)); break
                if best: break
        if best is None: irr.append(c)
        steps[c]=best
    return S,irr,steps
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):
        S,irr,st=reduce_info(i)
        print(i,idx[i][1],idx[i][2],idx[i][3],len(S),len(irr),irr[:12],flush=True)
