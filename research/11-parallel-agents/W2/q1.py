# Q1 : zeros du temoin (1,1,1,2,1,2,1,2,6) ; paires "deux blocs inseres" de niveau 0 ; pompes ; coeurs.
import collections,difflib,sys,math,os
sys.path.insert(0,'../PU'); sys.path.insert(0,'../S2')
from pumpcore import *
from s2classes import key_nY
f=sys.argv[1] if len(sys.argv)>1 else '1-1-1-2-1-2-1-2-6_1000000000'
L=[tuple(map(int,l.split())) for l in open('../S2/small_%s.txt'%f)]
Z=sorted((n,Y) for n,Y,d in L if d==0)
print(f,'zeros',len(Z))
W=[(cf(Y,n),n,Y) for n,Y in Z]
pairs=[]; st=collections.Counter()
for u,n0,Y0 in W:
    for w,n1,Y1 in W:
        dl=len(w)-len(u)
        if dl<=0 or dl>12: continue
        ops=[o for o in difflib.SequenceMatcher(None,u,w,autojunk=False).get_opcodes() if o[0]!='equal']
        if not(len(ops)==2 and all(o[0]=='insert' for o in ops)): continue
        Xb=w[ops[0][3]:ops[0][4]]; i=ops[0][1]
        if len(Xb)!=ops[1][4]-ops[1][3]: continue
        G1=mul(mul(Mw(u[:i]),Mw(Xb)),inv(Mw(u[:i])))
        ok=pairX(conj(G1,EnY(n0,Y0)))==(n1,Y1%n1)
        tr=G1[0]+G1[3]
        g=gamb(n0,Y0); s=Fr(rofg(g),m); two=G2of(G1,s) is not None
        st[(ok,tr,det(G1),two)]+=1
        if ok: pairs.append((n0,n1,tuple(Xb),tuple(w[ops[1][3]:ops[1][4]]),tr,two))
print('stats (conj ok, trace, det, bilaterale):',st.most_common())
for p in pairs[:25]: print('  ',p)
