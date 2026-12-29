exec(open('/tmp/agents/A/sev.py').read())
E,N,hs=setup(28,(1,4,8,3,5)); M=Mq(E)
c=(6,5); x=(E[0]-1)*6+E[1]*5; y=E[2]*6+(E[3]-1)*5; print(x,y,x//28,y//28)
cp=(x//28,y//28)
uu=pari('u')
def L(d): return sum((pari(cf)*uu**k for k,cf in d.items()),pari(0))
Mu=[[L(M[i][j]) for j in (0,1)] for i in (0,1)]
S=pari.matrix(2,2,[0,-1,1,0]); T=pari.matrix(2,2,[uu,1,0,1/uu])
v=vc(*c,S,T); vp=vc(*cp,S,T)
Lv=[Mu[0][0]*v[0]+Mu[0][1]*v[1],Mu[1][0]*v[0]+Mu[1][1]*v[1]]
for h in hs:
    xb=pari.subst(h,'q',uu**2)
    print([pari.simplify(Lv[i]/(xb*vp[i])) for i in (0,1)])
p=7;K=3;P=p**K
xb=hs[1]; x=hs[0]
th=hensel_root(xb,p,K,1); thp=hensel_root(x,p,K,1); print(th,thp,[hval_mod(xb,t,P) for t in th])
ub=sqrt_mod(th[0],p,K,1); print(ub, ub*ub%P)
A=[[ev_dict_mod(M[i][jj],ub,P) for jj in (0,1)] for i in (0,1)]
print(A, mulv(A,vcu(6,5,ub,P),P), vcu(6,5,ub,P))
vv=[int(pari.lift(pari.subst(pari.lift(t) if 0 else t,'u',pari.Mod(ub,P)))) for t in v]; print(vv)
ux=sqrt_mod(thp[0],p,K,1)
for uu in (ub,ux,P-ub,P-ux):
    A=[[ev_dict_mod(M[i][jj],uu,P) for jj in (0,1)] for i in (0,1)]
    xv=hval_mod(xb,uu*uu%P,P)
    Lm=mulv(A,vcu(6,5,uu,P),P); vp_=vcu(cp[0],cp[1],uu,P)
    eps=pow(pow(uu,-1,P),11,P)*xv%P
    print(uu,Lm,[eps*t%P for t in vp_],[-eps*t%P for t in vp_])
