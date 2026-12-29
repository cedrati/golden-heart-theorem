import collections,sys
L=[tuple(map(int,l.split())) for l in open(sys.argv[1])]
by=collections.defaultdict(list)
for n,Y,d in L: by[d//240].append((n,Y))
for q in [3,4,8,9,5,25,7,49,11,13,17,23,73,421]:
  out=[]
  for k in sys.argv[2:]:
    k=int(k); S=by[k]
    out.append((k,sorted(collections.Counter(n%q for n,Y in S).items())))
  print(q,out)
