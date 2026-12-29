import sys, numpy as np
from phlib import *
J=int(sys.argv[1]); which=sys.argv[2]  # S or J
rows=[]; ys=[]; info=[]
for c in range(5,46):
    for a in range(1,c):
        if gcd(a,c)!=1: continue
        kS,kJ,_,_=kap(a,c,J)
        y=kS[J] if which=='S' else kJ[J]
        S={(j,k):Sjk(j,k,a,c) for j in range(1,6) for k in range(1,6) if j+k in (2,4,6)}
        rows.append(S); ys.append(y); info.append((a,c))
pickle=__import__('pickle'); pickle.dump((rows,ys,info),open('raw_%d_%s.pkl'%(J,which),'wb'))
print(len(ys))
