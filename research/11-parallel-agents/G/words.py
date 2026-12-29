import sys; sys.path.insert(0,'.')
from census import *
from collections import Counter
def rots(w): return [w[i:]+w[:i] for i in range(len(w))]
def reversible(w): return tuple(reversed(w)) in rots(w)
def ispal(x): return x==x[::-1]
def twopal(w):
    # cyclic word = product of two palindromes (possibly empty)
    for r in rots(w):
        for i in range(len(r)+1):
            if ispal(r[:i]) and ispal(r[i:]): return (r[:i],r[i:])
    return None
rows=[x.rstrip('\n').split('\t') for x in open(BASE+'classes.tsv') if not x.startswith('#')][1:]
C=Counter()
for r in rows:
    w=tuple(map(int,r[1].split())); st=r[2]
    E,m,verts,res=analyse(w)
    C[(st,'rev' if reversible(w) else 'nonrev','adm0' if not res else 'adm>0')]+=1
for k,v in sorted(C.items()): print(k,v)
for w in [(1,9,11,2,2),(2,2,5,5,5),(1,2,2,11,9)]:
    print(w,'reversible',reversible(w),'two palindromes',twopal(w),'sum',sum(w),'len',len(w))
