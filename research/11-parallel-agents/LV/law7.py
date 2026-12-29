import collections,sys
for f in sys.argv[1:]:
    L=[tuple(map(int,l.split())) for l in open(f)]
    for q in (7,3,5):
      M=collections.defaultdict(collections.Counter)
      for n,Y,d in L: M[n%q][(d//240)%q]+=1
      print(f.split('/')[-1],q,{r:dict(M[r]) for r in sorted(M)})
