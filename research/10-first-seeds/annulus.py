import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
exec(open(_os.path.join(RES,'10-first-seeds/ideal.py')).read().split("\nif __name__")[0])
t_=open(_os.path.join(RES,'10-first-seeds/halves.py')).read(); exec("def info(m,E):"+t_.split("def info(m,E):")[1].split("\nG=[]")[0])
import numpy as np
from collections import Counter
L=[x.rstrip('\n').split('\t') for x in open(_os.path.join(RES,'10-first-seeds/classes.tsv')) if not x.startswith('#')][1:]
A1,A2=3-2*2**.5,(3-5**.5)/2
c=Counter(); rows=[]
for m,w,s,r in L:
    if s=='NONE' and r!='ideal': continue
    m=int(m); w=tuple(map(int,w.split()))
    mn=1.0
    for h in halves(info(m,Eof(w))):   # every half, not only the first one (numerical roots, numpy)
        x=h[::-1][::2]
        rt=np.abs(np.roots(x[::-1])) if len(x)>1 else np.array([1.0])
        mn=min(mn,rt.min(),1/rt.max())
    k=(s or r, 'hors anneau MOV' if mn<A1 else 'hors anneau conjecture' if mn<A2 else 'dedans')
    c[k]+=1; rows.append((s or r,m,w,round(mn,3)))
print(c)
print('jumelles',[r for r in rows if r[0]=='OPEN'])
G=sorted([r for r in rows if r[0]=='GIVES'],key=lambda r:-r[3]); print('GIVES les plus centrees',G[:6])
