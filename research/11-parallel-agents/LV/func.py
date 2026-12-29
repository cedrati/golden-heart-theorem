import collections,sys
from sympy import primerange
L=[tuple(map(int,l.split())) for l in open(sys.argv[1])]
L=[(n,Y,d//240) for n,Y,d in L]
for p in [2,3,4,8,16,5,25,7,49,9,27]+list(primerange(11,80)):
    M=collections.defaultdict(set)
    for n,Y,k in L:
        if n%p: M[n%p].add(k%p)
    amb=sum(len(v)>1 for v in M.values())
    M2=collections.defaultdict(set)
    for n,Y,k in L: M2[k%p].add(n%p)
    print(p,'n->k functional' if amb==0 else 'amb %d/%d'%(amb,len(M)), 'avg #n per k: %.2f'%(sum(len(v) for v in M2.values())/len(M2)), 'of', len(set(n%p for n,_,_ in L)))
