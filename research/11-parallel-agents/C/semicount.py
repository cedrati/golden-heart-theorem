import sys,pickle,math; sys.path.insert(0,'/tmp/agents/C')
from lib import *
from semi2 import fixed,cfx,semis_of
F=pickle.load(open('/tmp/agents/C/fert.pkl','rb'))
def nadm(w,depth=30):
    E=Eof(w); m=math.isqrt(-E[0]-E[3]); A=(E[0]-1,E[1],E[2],E[3]-1); adj=(A[3],-A[1],-A[2],A[0]); n=0
    for x in fixed(E):
        for s in semis_of(cfx(x,depth)):
            p,r=s.numerator,s.denominator
            if cprime(E,m,p,r): n+=1
            a,b=adj[0]*p+adj[1]*r, adj[2]*p+adj[3]*r
            if a%m==0 and b%m==0 and gcd(a//m,b//m)==1: n+=1
    return n
rows=readtsv(BASE+'classes.tsv')
import collections
res=collections.Counter(); zero=[]
for m,w,st,r in rows:
    m=int(m); w=tuple(map(int,w.split()))
    if m<3: continue
    tot=sum(nadm(w[i:]+w[:i]) for i in range(len(w)))
    res[st,tot>0]+=1
    if tot==0 and st!='NONE': zero.append((m,w,st))
    if tot==0 and st=='NONE': pass
print(res); print('classes non-NONE sans semi-convergent admissible:',zero)
