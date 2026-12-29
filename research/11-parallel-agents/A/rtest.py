exec(open("/tmp/agents/A/gform.py").read().split("\nif __name__")[0])
def unimod_gen(bnf,P,vec):
    nf=pari('b->b.nf')(bnf)
    I=pari.idealadd(nf,pari.idealhnf(nf,pari.lift(vec[0])),pari.idealhnf(nf,pari.lift(vec[1])))
    r=pari.bnfisprincipal(bnf,I,1)
    g=pari.Mod(pari.nfbasistoalg(nf,r[1]),P)
    return [pari.Mod(pari.lift(v),P)/g for v in vec], r[0]
def rtest(m,w,verbose=False):
    E,N,hs=setup(m,w); out=[]
    for i in (0,1):
        xb,x=hs[i],hs[1-i]
        bb=pari.bnfinit(xb,1); bx=pari.bnfinit(x,1)
        A=pari.matrix(2,2,[pari.Mod(N[a][b],xb) for a in (0,1) for b in (0,1)])
        K=pari.matker(A); kap,cl1=unimod_gen(bb,xb,[K[0,0],K[1,0]])
        B=[[pari.Mod(N[a][b],x) for b in (0,1)] for a in (0,1)]
        col=0 if (B[0][0]!=0 or B[1][0]!=0) else 1
        al,cl2=unimod_gen(bx,x,[B[0][col],B[1][col]])
        ia=0 if al[0]!=0 else 1
        be=[B[ia][j]/al[ia] for j in (0,1)]
        # check rank one
        ok1=all(B[a][j]==al[a]*be[j] for a in (0,1) for j in (0,1))
        qi=pari.Mod(q,x)**-1
        sk=[pari.subst(pari.lift(t),'q',qi) for t in kap]
        sG=[[pari.subst(G[a,b],'q',qi) for b in (0,1)] for a in (0,1)]
        l2=[sG[a][0]*sk[0]+sG[a][1]*sk[1] for a in (0,1)]
        rs=[l2[j]/be[j] if be[j]!=0 else None for j in (0,1)]
        r=rs[0] if rs[0] is not None else rs[1]
        xbm=pari.Mod(xb,x); t=r*xbm/(pari.Mod(q,x)-1)
        cp=pari.charpoly(t)
        out.append(dict(rank1=ok1,prop=(rs[0]==rs[1] or None in rs),cl=(str(cl1),str(cl2)),normt=pari.norm(t),integral=all(pari.denominator(cf)==1 for cf in pari.Vec(cp)), normr=pari.norm(r)))
    return out
if __name__=='__main__':
    m=int(sys.argv[1])
    for w in sys.argv[2:]: print(w,rtest(m,tuple(map(int,w.split(',')))),flush=True)
