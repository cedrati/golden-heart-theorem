import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
exec(open(_os.path.join(RES,'8-lean-tables/words.py')).read())
from c import X as XX
Fail=0; data=[]
allrows='all' in os.environ.get('MODE','')
for (key,L),r0 in zip(Cn.items(),rows):
    s0,a0,b0,m,t,c0=r0
    # seed with b0 = a0-m exact
    G10=mul(mul(gam(a0,s0),Ti),Si); G20=gam(b0,s0); E0=Ep(G10,G20)
    c1=c0+Fr(t,m); assert c1.denominator==c0.denominator
    best=None
    for r in L:
        if r['m']!=m: continue
        g1,g2=seed(r['a'],r['a']-r['m'],r['s']); assert (r['b']-r['a']+r['m'])%r['s']==0
        Er=Ep(g1,g2)
        try: hs=conj(Er,E0)
        except AssertionError: continue
        for h in hs:
            hp=mul(mul(G20,h),iv(g2)); 
            assert mul(mul(iv(hp),G10),mul(mul(W,h),W))==g1
            for k in range(-3,4):
                E2=mul(E0,E0); Z=I
                for _ in range(abs(k)): Z=mul(Z,E2 if k>0 else iv(E2))
                # Z commutes with E0 : h -> Z h ; h' = G20 Z h g2^-1
                hh=mul(Z,h); hq=mul(mul(G20,hh),iv(g2))
                H=mul(iv(hh),gof(c0.numerator,c0.denominator)); K=mul(iv(hq),gof(c1.numerator,c1.denominator))
                p=mul(mul(H,(1,1,0,1)),iv(H)); q=mul(mul(K,(1,1,0,1)),iv(K))
                n1=(p[0]-1,p[1],p[2],p[3]-1);m1=(q[0]-1,q[1],q[2],q[3]-1)
                if -mul(m1,mul(g2,n1))[2]<=0: continue
                if mul(g2,n1)[2]-mul(m1,g2)[2]<0: p,q=iv(p),iv(q)
                wp,wq,w1,w2=word(p)[0],word(q)[0],word(g1)[0],word(g2)[0]
                C=cost(wp)+cost(wq)+cost(w1)+cost(w2)
                if best is None or C<best[0]: best=(C+0*0,r['s'],r['a'],r['a']-r['m'],m,w1,w2,wp,wq,H,K,p,q,g1,g2)
    if best is None: Fail+=1; print('ECHEC',key[0],r0); continue
    data.append(best)
print('ok',len(data),'fail',Fail)
C=sorted(d[0] for d in data); print('cost',C[0],C[len(C)//2],C[-20:],sum(C))
print('letters',max(len(d[7])+len(d[8]) for d in data))
pickle.dump(data,open(_os.path.join(RES,'8-lean-tables/data/data.pkl'),'wb'))
