import sys; sys.path.insert(0,'.')
from census import *
rows=readtsv(BASE+'coincidences.tsv')
stats={}
lines=[]
for r in rows:
    w=tuple(map(int,r[1].split())); k=len(w)
    per=[]
    for i in range(k):
        wr=w[i:]+w[:i]
        E,m,verts,res=analyse(wr)
        so=[x for x in res if x['d2']==0 and x.get('D0')]
        per.append((len(res),len(so)))
    nadm=[a for a,b in per]; nso=[b for a,b in per]
    anyso=any(nso); 
    lines.append((r[0],r[1],nadm,nso))
    key=('soil' if anyso else 'nosoil', 'adm0all' if not any(nadm) else 'someadm')
    stats[key]=stats.get(key,0)+1
for l in lines:
    if not any(l[3]): print(l)
print(stats)
