import sys,math,random; sys.path.insert(0,'/tmp/agents/C')
from jet2 import *
from scan2 import scan
rows=readtsv(BASE+'classes.tsv')
NM=int(sys.argv[1])
sel=[]
rnd=random.Random(3)
neg=[r for r in rows if r[2]=='NONE' and r[3]!='ideal' and 24<=int(r[0])<=31]
for r in rows:
    if r[2]=='OPEN' or r[3]=='ideal' or (r[2]=='GIVES' and 24<=int(r[0])<=31): sel.append(r)
sel+=rnd.sample(neg,25)
from collections import defaultdict
agg=defaultdict(list)
for m,w,st,rs in sel:
    m=int(m); w=tuple(map(int,w.split())); E=Eof(w)
    cnt=[0,0]
    def cb(e,N,cp,v):
        cnt[0]+=1
        if v==0: cnt[1]+=1
    scan(E,m,NM,4,cb)
    key=st if st!='NONE' else ('ideal' if rs=='ideal' else 'negatif')
    agg[key].append(cnt[1]/cnt[0]*1000)
    print(key,m,w,'adm',cnt[0],'zeros d2',cnt[1],flush=True)
import statistics
for k,v in agg.items(): print(k,'n=%d'%len(v),'zeros d2 pour 1000 admissibles: med %.2f min %.2f max %.2f, fraction de classes sans zero %.2f'%(statistics.median(v),min(v),max(v),sum(1 for x in v if x==0)/len(v)))
