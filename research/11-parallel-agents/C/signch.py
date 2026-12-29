import sys,pickle,math
from collections import defaultdict
g,allv=pickle.load(open(sys.argv[1],'rb'))
L=sorted(((e/N, v/g/N**2, v//g, e, N) for v,e,N,cp in allv))
# small normalized values cluster points
small=[t for t in L if abs(t[1])<0.01 and t[4]>50]
cl=[]
for t in small:
    if cl and t[0]-cl[-1][-1][0]<0.003: cl[-1].append(t)
    else: cl.append([t])
for c in cl: print('x~%.5f'%(sum(t[0] for t in c)/len(c)), 'n=%d'%len(c), 'exemples',[(t[3],t[4],t[2]) for t in c[:4]])
