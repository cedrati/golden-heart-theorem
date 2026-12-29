import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
import pickle
from collections import Counter,defaultdict
from cls import cyc,E_of
seeds=pickle.load(open('seeds.pkl','rb'))
def ecls(E): r=cyc(E); return (E[0]+E[3],)+tuple(r)
Cn=pickle.load(open(_os.path.join(RES,'0-shared/mech/census3.pkl'),'rb'))
G=defaultdict(list)
for (s,key),L in Cn.items():
    for r in L: G[ecls(E_of(r['a'],r['b'],r['s']))].append((s,r['a'],r['b'],r['m'],bool(r['tor'])))
print('lignes',sum(map(len,G.values())),'classes E',len(G))
st=Counter()
for k,v in G.items():
    t=v[0][4]; st[(t,k in seeds,min(len(v),5))]+=1
for k in sorted(st): print('  (torique, classe de graine c.py, taille min(.,5))',k,st[k])
# trace (m^2) des classes non couvertes
big=Counter(abs(v[0][3]) for k,v in G.items() if k not in seeds); print('|m| des classes non couvertes',sorted(big.items())[:30])
mult=[(len(v),k,v[:3]) for k,v in G.items() if k not in seeds and len(v)>=4]; mult.sort(reverse=True); print('classes non couvertes de taille >=4 :',len(mult)); [print('   ',x) for x in mult[:8]]
