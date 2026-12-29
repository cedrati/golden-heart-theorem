import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
import sys; sys.argv=['x','1']
exec(open('census_inf.py').read().split("res={}; st=Counter()")[0])
f=open(_os.path.join(RES,'7-every-class/data/in.txt'),'w'); f.write("%d %d\n"%(C59.CU[0][0],C59.CU[1][0])); n=skip=0
for key,L in Cn.items():
    done=False
    for r in sorted(L,key=lambda r:abs(r['m'])):
        v=G[ecls(E_of(r['a'],r['b'],r['s']))]; r0=min(v,key=lambda r:(r['s'],r['a']))
        g1=mul(mul(gam(r0['a'],r0['s']),Ti),Si); g2=gam(r0['b'],r0['s']); X1=tuple(p-q for p,q in zip(mul(g1,W),g2))
        if X1[2] or X1[0]!=X1[3] or X1[0]==0: continue
        m,t=X1[0],X1[1]; step=abs(m)//gcd(abs(m),abs(t)) if t else 1
        Xs=[C59.X(g1,g2,0,uu) for uu in CU]
        f.write("%d %d %d %d %s\n"%(r0['s'],step,m,t," ".join(str(q) for x in Xs for q in (x[0],x[1],x[3])))); n+=1; done=True; break
    skip+=not done
print('cles',len(Cn),'ecrites',n,'sans graine utilisable',skip)
