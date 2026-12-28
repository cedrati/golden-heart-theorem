import pickle
from collections import Counter,defaultdict
R=pickle.load(open('hits.pkl','rb'))
def cf(a,s):
    o=[];p,q=s,a
    while q:o.append(p//q);p,q=q,p%q
    return o
def strip(x,y):
    i=0
    while i<min(len(x),len(y)) and x[i]==y[i]: i+=1
    j=0
    while j<min(len(x),len(y))-i and x[-1-j]==y[-1-j]: j+=1
    return tuple(x[:i]),tuple(x[i:len(x)-j]),tuple(y[i:len(y)-j]),tuple(x[len(x)-j:])
def nrm(x):
    y=x[:-1]+[x[-1]-1,1]; return [x,y]
D=defaultdict(list)
for s,a,m in R:
    best=None
    for X in nrm(cf(a,s)):
        for Y in nrm(cf(a-m,s)):
            t=strip(X,Y); k=(len(t[1])+len(t[2]),sum(t[1])+sum(t[2]))
            if best is None or k<best[0]: best=(k,t)
    p,c1,c2,q=best[1]
    if c1<=tuple(reversed(c1)): pass
    D[m].append((s,p,c1,c2,q))
for m in D:
    print('== m',m,len(D[m]),Counter((len(x[2]),len(x[3])) for x in D[m]).most_common(8))
for m in (5,7):
    for x in sorted(D[m])[:45]: print(m,*x)
