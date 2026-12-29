import sys,collections,itertools
def cf(a,b):
    out=[]
    while b:
        q=a//b; out.append(q); a,b=b,a-q*b
    return out
f=sys.argv[1]; h=int(sys.argv[2])
L=[tuple(map(int,l.split())) for l in open(f)]
T=collections.defaultdict(set)
for n,Y,d in L:
    u=cf(Y,n)
    if len(u)<2*h+1: continue
    T[(tuple(u[:h]),tuple(u[-h:]))].add(d//240)
amb=sum(len(v)>1 for v in T.values())
print('pairs',len(T),'ambiguous (head,tail)->level',amb)
H=collections.defaultdict(dict)
for (a,b),v in T.items():
    if len(v)==1: H[a][b]=next(iter(v))
heads=[a for a in H if len(H[a])>1]
tests=bad=0
for a1,a2 in itertools.combinations(heads,2):
    common=set(H[a1])&set(H[a2])
    for b1,b2 in itertools.combinations(common,2):
        tests+=1
        if H[a1][b1]-H[a1][b2]-H[a2][b1]+H[a2][b2]!=0: bad+=1
print('rectangle tests',tests,'violations',bad)
