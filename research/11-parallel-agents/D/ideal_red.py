import sys,itertools; sys.path.insert(0,'/tmp/agents/D')
exec(open('ideal_hnf.py').read().split("out=[]")[0])
def P_(d):
    lo=min(d); return lo,sp.Poly(toexpr({k-lo:v for k,v in d.items()}),u)
def divL(d,g):  # laurent d / poly g (exact)
    lo,p=P_(d); q,r=sp.div(p,g); assert r.is_zero
    return {i+lo:int(v) for i,v in enumerate(lowcoef(q)) if v}
F8=sp.Poly(u**4+1,u)
for m,w,st in classes:
    h=imul(Eof(w),W); M=M_poly(h); D=det_poly(M)
    g=P_(M[0][0])[1]
    for (i,j) in ((0,1),(1,0),(1,1)): g=sp.gcd(g,P_(M[i][j])[1])
    if g.as_expr()!=u**4+1: continue
    Mp=[[divL(M[i][j],F8) for j in (0,1)] for i in (0,1)]
    Dp=det_poly(Mp); lo=min(Dp); Phi=[Dp.get(lo+i,0) for i in range(max(Dp)-lo+1)]
    if Phi[-1]<0: Phi=[-c for c in Phi]
    assert Phi[-1]==1 and abs(Phi[0])==1, Phi
    HM,iM=lattice([Mp[i][j] for i in (0,1) for j in (0,1)]+[Dp],Phi)
    c,fl=sp.factor_list(P_(Dp)[1]); fs=[sp.Poly(f,u) for f,e in fl]
    res=[]
    for f in fs:
        xd0={i:int(v) for i,v in enumerate(lowcoef(f)) if v}
        r2=[]
        for par in (0,1):
            k=-(max(xd0)//2); k=k if k%2==par else k-1
            # x = Phi8*f with total parity par ; Phi8 centred (u^-2+u^2) is even, so parity of f-part = par
            xd={e+k:v for e,v in xd0.items()}; xb=pbar(xd); dif=padd(xb,xd,-1)
            lo2,num=P_(dif); qq,rr=sp.div(num,sp.Poly(u**2-1,u)); assert rr.is_zero
            yd={i+lo2+1:int(v) for i,v in enumerate(lowcoef(qq)) if v}
            Hx,ix=lattice([xd,xb,yd,Dp],Phi); r2.append((Hx==HM,iM,ix))
        res.append(r2)
    print(m,w,[(sp.degree(f)) for f in fs],res)
