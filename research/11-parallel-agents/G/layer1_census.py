import sys; sys.path.insert(0,'.')
from layer1 import *
rows=readtsv(BASE+'coincidences.tsv')
from collections import Counter
C=Counter()
f=open('layer1_census.txt','w')
for r in rows:
    w=tuple(map(int,r[1].split())); E,m,verts,res=analyse(w)
    strip_soil=any(x['d2']==0 and x.get('D0') for x in res)
    if strip_soil: C['strip']+=1; continue
    nr,na,out=layer1(w,3000,exact=True)
    good=[o for o in out if o[4]]
    C['layer1' if good else 'none']+=1
    f.write(f"{r[0]}\t{r[1]}\tadm_strip={len(res)}\tlayer1_tested={na}\tsoils={len(good)}\t"+'; '.join(f"{o[0][0]}/{o[0][1]}->{o[1][0]}/{o[1][1]} cf={cf(*o[0])}|{cf(*o[1])}" for o in good[:2])+'\n')
print(C)
