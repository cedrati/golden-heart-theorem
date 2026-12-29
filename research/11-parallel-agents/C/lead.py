import sys,math,pickle; sys.path.insert(0,'/tmp/agents/C')
from lib import *
from delta import adm
from collections import Counter
def run(w,NM,EW=4):
    E=Eof(w); m=math.isqrt(-E[0]-E[3]); M=Mof(E); C=Counter(); Z=0; ex={}
    sym=Counter(); par=Counter(); vi=Counter()
    for e,N,cp in adm(E,m,NM,EW):
        D,_=Dc(E,m,M,e,N)
        if D.iszero(): Z+=1; continue
        c=D.coeffs(); C[abs(c[-1])]+=1; ex.setdefault(abs(c[-1]),(e,N))
        # symmetry D(1/u) = s u^k D(u)
        mir=D.mirror(); sym[(tuple(mir.coeffs())==tuple(c), tuple(mir.coeffs())==tuple(-x for x in c), D.lo()+D.hi())]+=1
        # value at u=i : sum c_j i^(j+lo)
        val=sum(x*(1j)**((j+D.lo())%4) for j,x in enumerate(c)); vi[abs(val)<1e-9]+=1
    return C,Z,ex,sym,vi
for w in [(1,9,11,2,2),(1,2,2,11,9),(1,4,8,3,5),(2,2,5,5,5),(1,1,1,2,1,2,1,2,6)]:
    C,Z,ex,sym,vi=run(w,int(sys.argv[1]))
    print(w,'zeros',Z,'|coef dominant|:',sorted(C.items())[:12],'exemples',{k:ex[k] for k in sorted(ex)[:6]},'sym',dict(sym),'D(i)=0',dict(vi),flush=True)
