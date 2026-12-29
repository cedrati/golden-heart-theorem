"""Express strip soils as intermediate convergents [w1;...,w_{i-1}, j] of xi+=[w w w ...], modulo E."""
import sys,math; sys.path.insert(0,'.')
from census import *
from fractions import Fraction
def cfval(a):
    # [a0;a1,...] as (num,den)
    p,q=1,0
    for x in reversed(a): p,q=x*p+q,p
    return (p,q)
def labels(E,w):
    k=len(w); lab={}
    lab[canon(E,1,0) if False else (1,0)]=(0,0)
    seq=list(w)*3
    for i in range(1,2*k+2):
        for j in range(1,seq[i-1]+1):
            v=cfval(seq[:i-1]+[j])
            key=canon(E,*v)
            lab.setdefault(key,(i,j))
    return lab
rows=readtsv(BASE+'coincidences.tsv')
from collections import Counter
pat=Counter(); out=open('strip_soil_labels.tsv','w')
out.write("m\tword\tk\tsum\tlabel(c)=(i,j)\tlabel(c')\tc\tc'\n")
for r in rows:
    w=tuple(map(int,r[1].split())); E,m,verts,res=analyse(w)
    so=[x for x in res if x['d2']==0 and x.get('D0')]
    if not so: continue
    lab=labels(E,w); x=so[0]
    kc=canon(E,*x['c']); cp=x['cp']; kcp=canon(E,*cp) if cp[1] else cp
    lc=lab.get(kc); lcp=lab.get(kcp)
    out.write(f"{m}\t{r[1]}\t{len(w)}\t{sum(w)}\t{lc}\t{lcp}\t{x['c']}\t{cp}\n")
    if lc and lcp:
        # normalise i mod k
        k=len(w)
        pat[( (lc[0]-1)%k if lc[0] else 'inf', 'j=w' if lc[0] and lc[1]==w[(lc[0]-1)%k] else 'j<w',
              (lcp[0]-1)%k if lcp[0] else 'inf', 'j=w' if lcp[0] and lcp[1]==w[(lcp[0]-1)%k] else 'j<w')]+=1
    else: pat['unlabelled']+=1
for k,v in pat.most_common(): print(k,v)
