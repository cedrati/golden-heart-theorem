import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
import sys,re; sys.argv=['x','1']
exec(open('census_inf.py').read().split("res={}; st=Counter()")[0])
S={}
for key,L in Cn.items():
    for r in sorted(L,key=lambda r:abs(r['m'])):
        v=G[ecls(E_of(r['a'],r['b'],r['s']))]; r0=min(v,key=lambda r:(r['s'],r['a']))
        g1=mul(mul(gam(r0['a'],r0['s']),Ti),Si); g2=gam(r0['b'],r0['s']); X1=tuple(p-q for p,q in zip(mul(g1,W),g2))
        if X1[2] or X1[0]!=X1[3] or X1[0]==0: continue
        S.setdefault((r0['s'],X1[0]),(r0,g1,g2,X1)); break
c=Counter(); ex=[]
for l in open(_os.path.join(RES,'7-every-class/data/out.txt')):
    m=re.match(r's (\d+) m (-?\d+) pas (\d+) : (-?\d+)/(\d+)',l)
    if not m: continue
    s,M,st,e,N=map(int,m.groups())
    r0,g1,g2,X1=S[(s,M)]; a,b=r0['a'],r0['b']; ai,bi=pow(a,-1,s),pow(b,-1,s)
    # images of infinity / 0 by the seed matrices
    cands={'g1.0':Fr(g1[1],g1[3]) if g1[3] else None,'g1.oo':Fr(g1[0],g1[2]) if g1[2] else None,'g2.0':Fr(g2[1],g2[3]) if g2[3] else None,'g2.oo':Fr(g2[0],g2[2]) if g2[2] else None}
    x=Fr(e,N); hit=[k for k,v in cands.items() if v is not None and ((x-v)*M).denominator==1]
    hit2=[k for k,v in cands.items() if v is not None and (x-v).denominator in (1,) ]
    c[(tuple(hit),N//(s*st))]+=1
    if len(ex)<6: ex.append((s,M,st,'c=',x,{k:v for k,v in cands.items()}))
print(c.most_common(12)); [print(z) for z in ex]
