import collections,difflib
from pulib import *
f='../S2/small_2-2-5-5-5_1000000000.txt'
L=[tuple(map(int,l.split())) for l in open(f)]
by=collections.defaultdict(list)
for n,Y,d in L: by[d].append((cf(Y,n),n,Y))
c=0
for k,W in by.items():
    W=W[:300]
    for u,n0,Y0 in W:
        for w,n1,Y1 in W:
            dl=len(w)-len(u)
            if dl<=0 or dl>12: continue
            ops=[o for o in difflib.SequenceMatcher(None,u,w,autojunk=False).get_opcodes() if o[0]!='equal']
            if len(ops)==2 and all(o[0]=='insert' for o in ops):
                X=tuple(w[ops[0][3]:ops[0][4]]); Z=tuple(w[ops[1][3]:ops[1][4]])
                if len(X)==len(Z) and c<6:
                    c+=1; print(k//240,u,'\n   ',w,X,Z, 'ops',ops)
