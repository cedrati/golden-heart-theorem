import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
# test: P = h T~ h^-1, h=g2^-1 g1 ; Q = g1 (g2^-1 T g2)~ g1^-1, on all 767+741 coincidences
exec(open(_os.path.join(RES,'8-lean-tables/words.py')).read())
import sympy as sp
til=lambda g:mul(mul(W,g),W); T=(1,1,0,1)
d=[r[1:5] for r in pickle.load(open(_os.path.join(RES,'8-lean-tables/data/data.pkl'),'rb'))+pickle.load(open(_os.path.join(RES,'8-lean-tables/data/data2.pkl'),'rb'))]
rho_=C59.rho; ok=0; al=Counter()
for s,a,b,m in d:
    g1,g2=seed(a,b if False else a,s)[0],seed(b,b,s)[1]
    h=mul(iv(g2),g1); Pp=mul(mul(h,til(T)),iv(h)); Q=mul(mul(g1,til(mul(mul(iv(g2),T),g2))),iv(g1))
    r=True
    for uu in CU:
        X=C59.X(g1,g2,0,uu); 
        def R(M): # rho of integer matrix by word
            z=(1,0,0,1); u,ui,di=uu
            for k in word(M)[0]:
                pk=pow(u,k%(P-1),P); pi=pow(ui,k%(P-1),P); z=mm(mm(z,(pk,(pk-pi)*di%P,0,pi)),(0,P-1,1,0))
            return z
        r&= mm(X,R(Pp))==mm(R(Q),X) and X[2]%P==0
    B=[]; pn=qn=I
    for n in range(4): B.append(mul(mul(iv(qn),g2),pn)[2]); pn=mul(pn,Pp); qn=mul(qn,Q)
    be=(B[2]-2*B[1]+B[0])//2; alp=B[1]-B[0]-be
    Xi=tuple(p-q for p,q in zip(mul(g1,W),g2)); t=Xi[1]
    r&= be==m*m*s**3 or be==-m*m*s**3
    al[(be//(m*m*s**3), sp.Rational(alp,m*s*s) if m*s else 0)]+=1 if len(al)<6 else 0
    ok+=r
print(ok,len(d),list(al.items())[:6], (s,a,b,m,t,alp,be))
