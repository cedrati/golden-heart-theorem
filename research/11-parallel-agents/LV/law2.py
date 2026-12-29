import collections,sys
for f in sys.argv[1:]:
    L=[tuple(map(int,l.split())) for l in open(f)]
    M=collections.defaultdict(collections.Counter)
    for n,Y,d in L: M[n%16][(d//240)%8]+=1
    print(f); 
    for r in sorted(M): print('  n%16=',r,dict(M[r]))
