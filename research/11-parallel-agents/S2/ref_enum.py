"""Reference independante (methode brute de F/f7) : tous les (n,Y), n<=NMAX, gcd(n,m)=1, 5|12n(n^2-1),
racines Y de mY^2-tY+m mod n, cle de classe = celle du mot.  usage: ref_enum.py NMAX w1 [w2...]  -> ref_<w>_<NMAX>.txt"""
import sys, numpy as np
from math import gcd
from s2classes import wordkey, key_nY
NMAX=int(sys.argv[1]); words=[tuple(int(a) for a in s.split(',')) for s in sys.argv[2:]]
keys={}; ms=set()
for w in words:
    m,k=wordkey(w); keys[k]=w; ms.add(m)
assert len(ms)==1; m=ms.pop(); t=-m*m-2
out={w:[] for w in words}
for n in range(2,NMAX+1):
    if gcd(n,m)!=1 or (12*n*(n*n-1))%5: continue
    Ys=np.arange(n,dtype=np.int64)
    for Y in np.nonzero((m*Ys*Ys-t*Ys+m)%n==0)[0]:
        k=key_nY(m,n,int(Y))
        if k in keys: out[keys[k]].append((n,int(Y)))
for w in words:
    f=open('ref_%s_%d.txt'%('-'.join(map(str,w)),NMAX),'w')
    for n,Y in out[w]: f.write('%d %d\n'%(n,Y))
    print(w,len(out[w]))
