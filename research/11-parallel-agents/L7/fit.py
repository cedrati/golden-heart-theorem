from lam import Lam
import math, itertools
tab={}
for a in range(-30,31):
  for c in range(1,40):
    if math.gcd(a,c)==1: tab.setdefault((a%7,c%7),set()).add(Lam(a,c)%7)
print(len(tab), all(len(s)==1 for s in tab.values()))
t={k:next(iter(s)) for k,s in tab.items()}
sols=[]
for al,be,ga,de in itertools.product(range(7),repeat=4):
  if all((al*a*a+be*a*c+ga*c*c+de-v)%7==0 for (a,c),v in t.items()): sols.append((al,be,ga,de))
print(sols)
print(sorted(t.items()))
