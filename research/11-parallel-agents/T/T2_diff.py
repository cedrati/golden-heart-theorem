from tlib import *
from collections import Counter
for w in [(1,9,11,2,2),(1,3,3),(1,2,2),(3,3,3),(1,1,7)]:
    E,m,M,h=setup(w)
    T=triples(w,40)
    cnt=Counter(); prods=Counter()
    for t in T:
        n=t['n']
        if n<=2: continue
        dA=t['A'][0]-t['B'][0]; sA=t['A'][2]
        cnt[(dA, (t['a']-t['b'])%n==m%n, t['eps'])]+=1
        prods[(t['a']*t['b'])%n==(m*m*0)%n]+=0
    print(w,'m',m,'E',E,len(T),dict(cnt))
