import sys,pickle; sys.path.insert(0,'/tmp/agents/C')
from lib import *
from fractions import Fraction as Fr
F=pickle.load(open('/tmp/agents/C/fert.pkl','rb'))
def cfval(L):
    x=Fr(L[-1])
    for a in L[-2::-1]: x=a+1/x
    return x
def semis(w,depth):
    seq=(list(w)*depth)[:depth]
    S={}
    for j in range(1,len(seq)+1):
        for t in range(1,seq[j-1]+1):
            L=seq[:j-1]+[t]
            S[cfval(L)]=(j,t)
    return S
cnt={'c_semi':0,'cp_semi':0,'both':0,'none':0}
bad=[]
for m,w,E,c,cp in F:
    S=semis(w,3*len(w))
    x=Fr(*c) if c[1] else None; y=Fr(*cp) if cp[1] else None
    a=x in S; b=y in S
    cnt['c_semi']+=a; cnt['cp_semi']+=b; cnt['both']+=a and b; cnt['none']+= (not a and not b)
    if not b: bad.append((m,w,c,cp,cf(*cp)))
print(len(F),cnt); print(bad[:30])
