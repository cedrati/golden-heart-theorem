import sys,math; sys.path.insert(0,'.')
from census import *
rows=[x.rstrip('\n').split('\t') for x in open(BASE+'classes.tsv') if not x.startswith('#')][1:]
from collections import Counter
C=Counter(); ex=[]
for r in rows:
    m0=int(r[0]); w=tuple(map(int,r[1].split())); st=r[2]
    E=Eof(w)
    try: E_,m,verts,res=analyse(w)
    except Exception as e: C[(st,'err')]+=1; continue
    pairs=[x for x in res if x['cp_in_strip']]
    nz=[x for x in res if x['d2']==0]
    C[(st,'adm>0' if res else 'adm=0','pair' if pairs else 'nopair','d2zero' if nz else '-')]+=1
    if pairs and st!='GIVES': ex.append((r[0],r[1],st,pairs[:2]))
for k,v in sorted(C.items()): print(k,v)
print(ex[:10])
