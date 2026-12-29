import sys,math; sys.path.insert(0,'.')
from census import *
from strip import mul, inv
def walk_with_side(E):
    verts,edges,start=strip(E)
    # side: sign of position relative to geodesic: vertex x is on side of xi+ ... use order of appearance
    return verts,edges
rows=readtsv(BASE+'coincidences.tsv')
for r in rows[:60]:
    w=tuple(map(int,r[1].split())); E,m,verts,res=analyse(w)
    so=[x for x in res if x['d2']==0 and x.get('D0')]
    if not so: continue
    vk=[canon(E,*v) if v[1] else v for v in verts]
    s=[]
    for x in so:
        i=vk.index(canon(E,*x['c'])); cp=x['cp']; j=vk.index(canon(E,*cp) if cp[1] else cp)
        s.append((i,j))
    print(m,w,'sum',sum(w),'V',len(verts),'adm',len(res),'soilpos',s)
