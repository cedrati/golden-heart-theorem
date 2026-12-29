# controle : dinf contre un BFS sur les fractions de denominateur <= 25 et |x| <= 3
from farey import dinf, norm
from math import gcd
from collections import deque
B=25
V=[(1,0)]+[(a,b) for b in range(1,B+1) for a in range(-3*b-1,3*b+2) if gcd(a,b)==1]
idx={v:i for i,v in enumerate(V)}
adj={v:[] for v in V}
for i,x in enumerate(V):
    for y in V[i+1:]:
        if abs(x[0]*y[1]-x[1]*y[0])==1: adj[x].append(y); adj[y].append(x)
D={(1,0):0}; q=deque([(1,0)])
while q:
    x=q.popleft()
    for y in adj[x]:
        if y not in D: D[y]=D[x]+1; q.append(y)
bad=sum(1 for v in V if abs(v[0])<=2*v[1] and D.get(v)!=dinf(v))
print('verifies',sum(1 for v in V if abs(v[0])<=2*v[1]),'desaccords',bad)
