from step2_jones import *
from collections import Counter
for vert in [(1,-1),(-1,1)]:
  rel=Counter(); fails=0
  for s in range(3,40):
    tab={}
    for x in range(1,s):
        if gcd(x,s)==1: tab.setdefault(canon_from_bracket(bracket(cf(s,x),vert)),[]).append(x)
    for a0 in range(1,s):
        if gcd(a0,s)!=1: continue
        a=-a0; y=pow(a%s,-1,s); g=(a,(a*y-1)//s,s,y)
        xs=tab.get(Jq(g))
        if not xs: fails+=1; continue
        rel[tuple(sorted({ 'x=a0' if x==a0 else 'x=-a0' if (x+a0)%s==0 else 'x=a0^-1' if (x*a0)%s==1 else 'x=-a0^-1' if (x*a0)%s==s-1 else 'autre' for x in xs}))]+=1
  print(vert,'echecs',fails,rel.most_common(6))
