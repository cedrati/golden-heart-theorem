import sys,collections
def cf(a,b):
    out=[]
    while b:
        q=a//b; out.append(q); a,b=b,a-q*b
    return out
f=sys.argv[1]; K=int(sys.argv[2]); h=int(sys.argv[3])
L=[tuple(map(int,l.split())) for l in open(f)]
H=collections.defaultdict(collections.Counter); T=collections.defaultdict(collections.Counter)
for n,Y,d in L:
    k=d//240
    if abs(k)>K: continue
    u=cf(Y,n)
    H[tuple(u[:h])][k]+=1; T[tuple(u[-h:])][k]+=1
for name,D in (('head',H),('tail',T)):
    amb=sum(1 for c in D.values() if len(c)>1)
    print(name,'keys',len(D),'ambiguous',amb)
    for key,c in sorted(D.items(),key=lambda x:-sum(x[1].values()))[:12]: print('  ',key,dict(c))
