import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
exec(open(_os.path.join(RES,'8-lean-tables/words.py')).read())
def find(s,a,m,NM=60):
    g1,g2=seed(a,a-m,s); X1=tuple(p-q for p,q in zip(mul(g1,W),g2)); t=X1[1]; print(s,a,m,X1)
    step=abs(m)//gcd(m,t); Xs=[C59.X(g1,g2,0,uu) for uu in CU]
    for N in range(step,NM*step+1,step):
        for e in range(N):
            if gcd(e,N)>1: continue
            f=Fr(e,N)+Fr(t,m)
            if f.denominator!=N: continue
            if all(mm(X,par(gof(e,N),uu))==mm(par(gof(f.numerator,N),uu),X) for X,uu in zip(Xs,CU)): return (s,a%s,(a-m)%s,m,t,Fr(e,N))
for s,a in ((85,52),(85,67),(265,167)): print(find(s,a,6))
print(find(151,112,9,30)); print(find(1339,203,9,30)); print(find(1685,448,9,30))
