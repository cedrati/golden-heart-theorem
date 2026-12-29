import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
# list all classes: seed (s,a,b), m,t and the cusp
import sys,re,os; os.chdir(_os.path.join(RES,'2-heart')); sys.path[:0]=[_os.path.join(RES,'2-heart'),_os.path.join(RES,'3-lambda'),_os.path.join(RES,'1-slope-and-core')]; sys.argv=['x','1']
exec(open('census_inf.py').read().split("res={}; st=Counter()")[0])
import pickle
rows=[]
for key,L in Cn.items():
    for r in sorted(L,key=lambda r:abs(r['m'])):
        v=G[ecls(E_of(r['a'],r['b'],r['s']))]; r0=min(v,key=lambda r:(r['s'],r['a']))
        g1=mul(mul(gam(r0['a'],r0['s']),Ti),Si); g2=gam(r0['b'],r0['s']); X1=tuple(p-q for p,q in zip(mul(g1,W),g2))
        if X1[2] or X1[0]!=X1[3] or X1[0]==0: continue
        rows.append((r0['s'],r0['a'],r0['b'],X1[0],X1[1],len(L),len(v),key)); break
cus=[tuple(map(int,m)) for m in re.findall(r's (\d+) m (-?\d+) pas (\d+) : (-?\d+)/(\d+)',open(_os.path.join(RES,'7-every-class/data/out.txt')).read())]
print(len(Cn),len(rows),len(cus),len({r[:5] for r in rows}))
assert all(r[0]==c[0] and r[3]==c[1] for r,c in zip(rows,cus))
print('coincidences',sum(len(v) for v in G.values()), 'G',len(G), rows[:5])
pickle.dump([r[:5]+(Fr(c[3],c[4]),) for r,c in zip(rows,cus)],open(_os.path.join(RES,'8-lean-tables/data/seeds.pkl'),'wb'))
