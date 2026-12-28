src=open('flank.py').read().split("for p,NM in")[0]
exec(src)
from collections import defaultdict
for p,NM in ((3,100),(4,85),(5,76)):
    o=run(p,NM); G=defaultdict(set);B=defaultdict(set)
    for good,l,r,M,Rr,m in o:
        # M: K numerator=M[0]=l0, l1=M[1] (inverse-side), L frac N/M[2]; right R[0]/R[1]
        if M[0]==Rr[0]: (G if good else B)[M[0]].add((M[1],Rr[1]))
    print('p',p)
    for N in sorted(set(G)):
        print(' N',N,'exact (l1,r2):',sorted(G[N]),'| non:',sorted(B[N]-G[N])[:14], '| melange',len(B[N]&G[N]))
