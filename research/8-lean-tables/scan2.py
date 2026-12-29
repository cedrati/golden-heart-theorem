import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
exec(open(_os.path.join(RES,'8-lean-tables/words.py')).read())
from collections import defaultdict,Counter
find=[p for p in [_os.path.join(RES,'3-lambda'),RES] ]
R=pickle.load(open(_os.path.join(RES,'1-slope-and-core/hits.pkl'),'rb')); print('hits',len(R),R[:3],Counter(m for s,a,m in R))
S={r for r in rows}|{(19,11,4,7,6,Fr(3,7)),(155,32,24,8,6,Fr(11,24)),(151,31,22,9,8,Fr(7,27)),(4045,718,709,9,5,Fr(28,45)),(85,52,46,6,8,Fr(1,3)),(151,112,103,9,8,Fr(7,27)),(1339,203,194,9,8,Fr(7,27)),(1685,448,439,9,10,Fr(4,27)),(85,67,61,6,8,Fr(1,3))}
cl=defaultdict(list)
for s0,a0,b0,m,t,c0 in sorted(S):
    G10=mul(mul(gam(a0,s0),Ti),Si); G20=gam(b0,s0); X1=tuple(p-q for p,q in zip(mul(G10,W),G20))
    if (X1[0],X1[1])!=(m,t): print('!!',s0,a0,b0,X1,m,t); continue
    E0=Ep(G10,G20); cl[m,ecls(E0)].append((G10,G20,E0,c0,c0+Fr(t,m)))
orb=lambda a,s:min(a%s,s-a%s,pow(a,-1,s),s-pow(a,-1,s))
_o,DD=pickle.load(open(_os.path.join(RES,'6-the-136/data/p.pkl'),'rb')); R=sorted(R)+[r for v in DD.values() for r in sorted(v)]
seen=set();R2=[]
for s,a,m in R:
    k=(s,orb(a,s),orb(a-m,s))
    if k not in seen: seen.add(k); R2.append((s,a,m))
R=R2; print('a symetrie pres',len(R),Counter(m for s,a,m in R))
data=[];miss=[]
for s,a,m in R:
    g1,g2=seed(a,a-m,s); Er=Ep(g1,g2); best=None
    for G10,G20,E0,c0,c1 in cl.get((m,ecls(Er)),[]):
        try: hs=conj(Er,E0)
        except AssertionError: continue
        for h in hs:
            for k in range(-3,4):
                E2=mul(E0,E0); Z=I
                for _ in range(abs(k)): Z=mul(Z,E2 if k>0 else iv(E2))
                hh=mul(Z,h); hq=mul(mul(G20,hh),iv(g2)); assert mul(mul(iv(hq),G10),mul(mul(W,hh),W))==g1
                H=mul(iv(hh),gof(c0.numerator,c0.denominator)); K=mul(iv(hq),gof(c1.numerator,c1.denominator))
                p=mul(mul(H,(1,1,0,1)),iv(H)); q=mul(mul(K,(1,1,0,1)),iv(K))
                n1=(p[0]-1,p[1],p[2],p[3]-1);m1=(q[0]-1,q[1],q[2],q[3]-1)
                if -mul(m1,mul(g2,n1))[2]<=0: continue
                if mul(g2,n1)[2]-mul(m1,g2)[2]<0: p,q=iv(p),iv(q)
                w=[word(x)[0] for x in (g1,g2,p,q)]; C=sum(map(cost,w))
                if best is None or C<best[0]: best=(C,s,a,a-m,m,*w)
    if best: data.append(best)
    else: miss.append((s,a,m))
print('ok',len(data),'miss',len(miss),miss[:10],Counter(x[2] for x in miss)); C=sorted(d[0] for d in data); print(C[0],C[len(C)//2],C[-10:])
pickle.dump(data,open(_os.path.join(RES,'8-lean-tables/data/data2.pkl'),'wb'))
