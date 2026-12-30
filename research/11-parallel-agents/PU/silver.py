# Traces of the neutral pumps found in the data of S2 (pairs of equal level, two inserted blocks, confirmed as a conjugation by G1),
# and the real quadratic field Q(sqrt D0) of their eigenvalue. Run: python3 silver.py (a few minutes). Output: silver.txt
import collections,difflib,math,sys
import os; os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,'.')
from pulib import *
def field(t,d):
    # disc t^2-4d = f^2 * D0 ; return squarefree D0
    D=t*t-4*d; s=1; D0=D
    for p in range(2,int(abs(D)**0.5)+2):
        while D0%(p*p)==0: D0//=p*p
    return D0
files=['1-9-11-2-2_100000000000','2-2-5-5-5_1000000000','1-4-8-3-5_1000000000','1-1-1-2-1-2-1-2-6_1000000000','1-27-27_1000000000']
tot=collections.Counter()
for f in files:
    L=[tuple(map(int,l.split())) for l in open('../S2/small_%s.txt'%f)]
    by=collections.defaultdict(list)
    for n,Y,d in L: by[d].append((cf(Y,n),n,Y))
    tr=collections.Counter(); fl=collections.Counter()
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
                if pairX(conj(G1,EnY(n0,Y0)))!=(n1,Y1%n1): continue
                t=abs(G1[0]+G1[3]); d=det(G1); tr[(t,d)]+=1; fl[field(t,d)]+=1
    print(f,'traces (|tr|,det):',dict(tr.most_common(8)),' corps Q(sqrt D0):',dict(fl))
    tot.update(fl)
print('total',dict(tot))
