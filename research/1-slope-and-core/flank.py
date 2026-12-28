from slope import eq,gcd
def cf(a,b):
    o=[]
    while b:o.append(a//b);a,b=b,a%b
    return o
def mat(c):
    M=(1,0,0,1)
    for t in c: a,b,cc,d=M; M=(a*t+b,a,cc*t+d,cc)
    return M
def mul(A,B): return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
import sys
from collections import defaultdict
def run(p,NM):
    # flank as matrix of continued fraction, both parities; left L, right R
    fl=[]
    for N in range(1,NM):
        for e in range(1,N+1):
            if gcd(N,e)>1: continue
            c=cf(N,e)
            fl.append((c,mat(c)))
            if c[-1]>1: d=c[:-1]+[c[-1]-1,1]; fl.append((d,mat(d)))
            elif len(c)==1: pass
    xs=(1,2,5); C=[mat([x+p-1,1,x]) for x in xs]; C2=[mat([x,x+p+1]) for x in xs]
    D=[tuple(a-b for a,b in zip(U,V)) for U,V in zip(C,C2)]
    # s equality: (l0,l1) D (r0,r2)^T =0 for each x ; numerator diff = m
    idx=defaultdict(list)
    for c,M in fl: idx[(M[0],M[2])].append((c,M))
    out=[]
    lefts={}
    for c,M in fl: lefts.setdefault((M[0],M[1]),[]).append((c,M))
    import numpy as np
    keys=np.array(list(idx.keys()),dtype=np.int64)
    for (l0,l1),Ls in lefts.items():
        ok=np.ones(len(keys),bool)
        for d in D: ok&=((l0*d[0]+l1*d[2])*keys[:,0]+(l0*d[1]+l1*d[3])*keys[:,1])==0
        for r in map(tuple,keys[ok]):
            for c,M in Ls:
                for k,R in idx[r]:
                    good=True
                    for U,V in zip(C,C2):
                        X=mul(mul(M,U),R);Y=mul(mul(M,V),R); s=X[0]; a,b=X[2]%s,Y[2]%s
                        if not(eq(a,b,s) or eq(s-a,s-b,s)): good=False;break
                    out.append((good,tuple(c),tuple(k),(M[0],M[1],M[2]),(R[0],R[2],R[1]),abs(X[2]-Y[2])))
    return out
for p,NM in ((3,120),(4,90),(5,130)):
    o=run(p,NM); g=[t for t in o if t[0]]
    print('p',p,'meme s:',len(o),'exact:',len(g))
    for t in sorted(g,key=lambda t:t[3][0])[:22]: print('  ',t[1],t[2],'g=%d/%d'%(t[3][0],t[3][2]),'d=%d/%d'%(t[4][0],t[4][1]),'m',t[5])
    print('  numerateurs communs exacts',sorted({(t[3][0],t[4][0]) for t in g})); print('  non exacts',sorted({(t[3][0],t[4][0]) for t in o if not t[0]})[:25])
