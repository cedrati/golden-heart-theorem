"""Recensement exact, couches 0 et 1, pour les 166 classes fertiles (mots de coincidences.tsv)."""
import sys, os, pickle, time
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from lines import *
from lib import readtsv
BASE=os.path.join(HERE,'../../10-first-seeds/')
rows=readtsv(BASE+'coincidences.tsv')
out={}; t0=time.time()
f=open('census01.txt','w')
for r in rows:
    w=tuple(map(int,r[1].split()))
    E,m,S,res=layer01(w)
    z=[x for x in res if not x.get('line')]
    lines=[x for x in res if x.get('line')]
    soils=[x for x in z if x['soil']]
    d0=[x for x in soils if x['dist']==0]; d1=[x for x in soils if x['dist']==1]
    nonsoil=[x for x in z if not x['soil']]
    full=sum(len(x['full']) for x in lines); maxdeg=max(x['maxdeg'] for x in lines)
    out[w]=dict(E=E,m=m,z=z,lines=lines)
    best=0 if d0 else (1 if d1 else '>=2')
    f.write(f"{m}\t{r[1]}\tmin_dist={best}\tsols_d0={len(d0)}\tsols_d1={len(d1)}\tzeros_non_sols={len(nonsoil)}\tclasses_pleines={full}\tdeg_max={maxdeg}\n")
    f.flush()
pickle.dump(out,open('census01.pkl','wb'))
print('fini',time.time()-t0)
