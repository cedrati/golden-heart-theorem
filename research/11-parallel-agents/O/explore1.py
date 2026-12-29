import pickle, math
from collections import Counter
g,V=pickle.load(open('../C/vals_1_9_11_2_2_1000.pkl','rb'))
E=(-575,-232,-518,-209); m=28
print(V[:3])
def Q(e,N): return e*(E[2]*e+E[3]*N)-N*(E[0]*e+E[1]*N)  # det(f,Ef)
rows=[]
for d,e,N,cp in V:
    n=Q(e,N)//m
    rows.append((abs(d),d,n,e,N,cp))
rows.sort()
for r in rows[:40]: print(r, r[1]/r[2])
import numpy as np
D=np.array([r[1] for r in rows],float); Nn=np.array([r[2] for r in rows],float)
print(np.corrcoef(D,Nn))
print(Counter(np.sign(D*Nn)))
