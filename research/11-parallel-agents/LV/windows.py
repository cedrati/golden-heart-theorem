import sys,collections,difflib
def cf(a,b):
    out=[]
    while b:
        q=a//b; out.append(q); a,b=b,a-q*b
    return out
def norm(w):  # canonical: last digit >1 unless len1
    return w
f=sys.argv[1]; K=int(sys.argv[2]) if len(sys.argv)>2 else 400
L=[tuple(map(int,l.split())) for l in open(f)]
G=collections.defaultdict(collections.Counter)
W2L=collections.defaultdict(collections.Counter)
for n,Y,d in L:
    k=d//240
    if abs(k)>K: continue
    u=cf(Y,n); v=cf((Y+28)%n,n)
    sm=difflib.SequenceMatcher(None,u,v,autojunk=False)
    wins=[]
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag!='equal':
            wins.append((tuple(u[i1:i2]),tuple(v[j1:j2]), i1==0 or i2==len(u)))
    key=tuple(sorted((a,b) for a,b,e in wins if not e))
    G[k][key]+=1; W2L[key][k]+=1
amb=[(key,c) for key,c in W2L.items() if len(c)>1]
print('distinct inner-window keys',len(W2L),'ambiguous',len(amb))
for key,c in sorted(W2L.items(),key=lambda x:-sum(x[1].values()))[:25]:
    print(sum(c.values()),dict(c),key)
