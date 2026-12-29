import sys,collections,difflib
def cf(a,b):
    out=[]
    while b:
        q=a//b; out.append(q); a,b=b,a-q*b
    return out
f=sys.argv[1]
L=[tuple(map(int,l.split())) for l in open(f)]
by=collections.defaultdict(list)
for n,Y,d in L: by[d//240].append(cf(Y,n))
blocks=collections.Counter(); levs=collections.Counter()
for k,W in by.items():
    W=W[:400]
    for u in W:
        for w in W:
            dl=len(w)-len(u)
            if dl<=0 or dl>12 or dl%2: continue
            ops=[o for o in difflib.SequenceMatcher(None,u,w,autojunk=False).get_opcodes() if o[0]!='equal']
            if len(ops)==2 and all(o[0]=='insert' for o in ops):
                X=tuple(w[ops[0][3]:ops[0][4]]); Z=tuple(w[ops[1][3]:ops[1][4]])
                if len(X)==len(Z):
                    blocks[(X,Z)]+=1; levs[k]+=1
print(f.split('/')[-1]); print(' blocks',blocks.most_common(10)); print(' levels with families',sorted(levs.items(),key=lambda x:abs(x[0]))[:15])
