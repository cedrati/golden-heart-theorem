import sys,math,random; sys.path.insert(0,'/tmp/agents/C')
from jet2 import *
from scan2 import scan
import lib
rows=readtsv(BASE+'classes.tsv')
NM=int(sys.argv[1]); lo,hi=int(sys.argv[2]),int(sys.argv[3])
st=[r for r in rows if r[2]=='NONE' and lo<=int(r[0])<=hi]
tot=0; fp=[]
for m,w,s,rs in st:
    m=int(m); w=tuple(map(int,w.split())); E=Eof(w); Z=[]
    scan(E,m,NM,4,lambda e,N,cp,v: Z.append((e,N)) if v==0 else None)
    tot+=1
    if Z: fp.append((m,w,rs,Z[:4],len(Z))); print(m,w,rs,Z[:4],len(Z),flush=True)
print('classes steriles testees',tot,'avec un zero de d2 (N<=%d)'%NM,len(fp))
