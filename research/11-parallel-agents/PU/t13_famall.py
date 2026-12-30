# Pour chaque classe : paires (u,w) de meme niveau, w = u + 2 blocs inseres (comme famfind de LV).
# Teste : X_w = G1 X_u G1^-1 avec G1 = M_H M_X M_H^-1 (H = prefixe avant le 1er bloc) ?
import collections,difflib,sys
from pulib import *
files=['1-9-11-2-2_100000000000','2-2-5-5-5_1000000000','1-4-8-3-5_1000000000','1-1-1-2-1-2-1-2-6_1000000000','1-27-27_1000000000']
for f in files:
    L=[tuple(map(int,l.split())) for l in open('../S2/small_%s.txt'%f)]
    by=collections.defaultdict(list)
    for n,Y,d in L: by[d].append((cf(Y,n),n,Y))
    st=collections.Counter(); blk=collections.Counter()
    for k,W in by.items():
        W=W[:300]
        for u,n0,Y0 in W:
            for w,n1,Y1 in W:
                dl=len(w)-len(u)
                if dl<=0 or dl>12: continue
                ops=[o for o in difflib.SequenceMatcher(None,u,w,autojunk=False).get_opcodes() if o[0]!='equal']
                if not(len(ops)==2 and all(o[0]=='insert' for o in ops)): continue
                Xb=w[ops[0][3]:ops[0][4]]; i=ops[0][1]
                if len(Xb)!=ops[1][4]-ops[1][3]: continue
                G1=mul(mul(Mw(u[:i]),Mw(Xb)),inv(Mw(u[:i])))
                Xu=EnY(n0,Y0); Xw=EnY(n1,Y1)
                Xc=conj(G1,Xu); ok= pairX(Xc)==(n1,Y1%n1)
                st[(ok, det(G1))]+=1
                if ok: blk[(tuple(Xb),tuple(w[ops[1][3]:ops[1][4]]))]+=1
    print(f,dict(st)); print('    blocs (conjugaison):',blk.most_common(4))
