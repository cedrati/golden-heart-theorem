import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
# Couverture par classes de conjugaison : graines (c.py, note 59) vs recensement (census3, s<3000) et hits (s<30000)
import sys,pickle
sys.path.insert(0,_os.path.join(RES,'3-lambda'))
from collections import Counter,defaultdict
import c as C59
from cls import cyc,E_of,mul
inv=lambda M:(M[3],-M[1],-M[2],M[0])
W=(0,1,1,0)
def ecls(E):
    r=cyc(E); return (E[0]+E[3],)+tuple(r) if r else None
seeds=defaultdict(list)
M=int(sys.argv[1]) if len(sys.argv)>1 else 25
for m in range(1,M+1):
    for t in range(0,m):
        for z,x,j,g1,g2 in C59.seeds(m,t,150):
            E=mul(mul(inv(g2),g1),W)
            k=ecls(E); seeds[k].append((m,t,z,x,j))
print('classes de graines',len(seeds))
Cn=pickle.load(open(_os.path.join(RES,'0-shared/mech/census3.pkl'),'rb'))
def rcls(r): return ecls(E_of(r['a'],r['b'],r['s']))
cov=Counter(); unk=Counter()
for (s,key),L in Cn.items():
    for r in L:
        k=rcls(r); hit=k in seeds
        cov[(bool(r['tor']),hit)]+=1
        if not hit: unk[(r['m'],k)]+=1
print('lignes du recensement (torique?, couverte?):',dict(cov))
print('classes E non couvertes (m, classe) :',unk.most_common(30))
kc=Counter()
for key,L in Cn.items():
    kc[(any(r['tor'] for r in L), any(rcls(r) in seeds for r in L), all(rcls(r) in seeds for r in L))]+=1
print('cles du recensement (torique?, une couverte?, toutes?):',dict(kc))
R=pickle.load(open(_os.path.join(RES,'1-slope-and-core/hits.pkl'),'rb'))
hc=Counter((m,ecls(E_of(a,a-m,s)) in seeds) for s,a,m in R); print('hits s<30000 (m, couvert):',sorted(hc.items()))
for k in [ecls(E_of(52,46,85)),ecls(E_of(57,54,445)),ecls(E_of(58,54,395))]: print('classe',k,'graines',seeds.get(k,[])[:4])
pickle.dump(dict(seeds),open('seeds.pkl','wb'))
