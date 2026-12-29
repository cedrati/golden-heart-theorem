import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
import sys; sys.argv=['x','1']
exec(open('census_inf.py').read().split("res={}; st=Counter()")[0])
import time
res=pickle.load(open('census_inf3.pkl','rb'))
keys=[key for key,L in Cn.items() if not any(r['tor'] for r in L) and not any(res.get(ecls(E_of(r['a'],r['b'],r['s']))) for r in L)]
print(len(keys),'s min..max',min(k[0] for k in keys),max(k[0] for k in keys))
def seed(r):
    g1=mul(mul(gam(r['a'],r['s']),Ti),Si); g2=gam(r['b'],r['s']); X1=tuple(p-q for p,q in zip(mul(g1,W),g2)); return g1,g2,X1
info=[]; 
for key in keys:
    best=None
    for r in Cn[key]:
        v=G[ecls(E_of(r['a'],r['b'],r['s']))]; r0=min(v,key=lambda r:(r['s'],r['a'])); g1,g2,X1=seed(r0)
        if X1[2] or X1[0]!=X1[3]: continue
        m,t=X1[0],X1[1]; step=abs(m)//gcd(abs(m),abs(t)) if t else 1
        com=all(mm(C59.X(g1,g2,0,uu),(uu[0],1,0,uu[1]))==mm((uu[0],1,0,uu[1]),C59.X(g1,g2,0,uu)) for uu in CU)
        c=(step,abs(m),t%m,com,g1,g2,m,t,r0['s'])
        if best is None or c[:2]<best[:2]: best=c
    info.append((key[0],best))
print('sans graine triangulaire',sum(b is None for _,b in info),'commute a T',Counter(b[3] for _,b in info if b))
print('pas (denominateur de la translation):',sorted(b[0] for _,b in info if b)); print('|m|',sorted(b[1] for _,b in info if b))
pickle.dump(info,open(_os.path.join(RES,'5-last-sixty/data/info60.pkl'),'wb'))
# prolonge la recherche, pour les pas petits
t0=time.time(); found=0; tried=[]
for s,b in sorted((x for x in info if x[1]),key=lambda x:x[1][0]):
    step,am,_,com,g1,g2,m,t,s0=b
    if not com or time.time()-t0>420: continue
    Xs=[C59.X(g1,g2,0,uu) for uu in CU]; ok=None; k=4; tb=time.time()
    while ok is None and time.time()-tb<14:
        N=k*step; k+=1
        for e in range(N):
            if gcd(e,N)>1: continue
            f=Fr(e,N)+Fr(t,m)
            if f.denominator!=N: continue
            uu=CU[0]; h=rho(gof(e,N),uu); h2=rho(gof(f.numerator,N),uu); A=Xs[0]
            if ((A[0]*h[0]+A[1]*h[2])*h2[2]-(A[2]*h[0]+A[3]*h[2])*h2[0])%P: continue
            if all(mm(Xm,par(gof(e,N),w))==mm(par(gof(f.numerator,N),w),Xm) for Xm,w in zip(Xs,CU)): ok=(e,N);break
    found+=ok is not None; tried.append((s,am,step,k-1,ok))
print('prolonges',len(tried),'trouves',found); [print(x) for x in tried]
