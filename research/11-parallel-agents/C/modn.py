import sys,pickle,math
g,allv=pickle.load(open(sys.argv[1],'rb'))
G=int(sys.argv[2]) if len(sys.argv)>2 else g
W=[v//G for v,*_ in allv]
miss=[n for n in range(2,3000) if all(x%n for x in W)]
print('gcd',g,'modules n<3000 ou d2/%d n est jamais 0 mod n:'%G,miss[:40])
from collections import Counter
for n in miss[:6]: print(n,sorted(Counter(x%n for x in W).items())[:30])
