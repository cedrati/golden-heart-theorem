import sys; sys.path.insert(0,'/tmp/agents/D')
from lib import *
from collections import defaultdict
def divisors(n):
    out=[];i=1
    while i*i<=n:
        if n%i==0: out+=[i] if i*i==n else [i,n//i]
        i+=1
    return out
tsv={}
for l in open('/home/claude/golden-heart-theorem/research/10-first-seeds/classes.tsv'):
    if l.startswith('#') or l.startswith('a-b'): continue
    m,w,st,*r=l.rstrip('\n').split('\t'); w=tuple(map(int,w.split()))
    E=Eof(w); assert E[0]+E[3]==-int(m)**2 and E[0]*E[3]-E[1]*E[2]==-1, (m,w)
    k=(int(m),class_word(E))
    assert k not in tsv, ('DOUBLON',k); tsv[k]=(st,r[0] if r else '')
print('tsv entries',len(tsv))
mine=set()
for m in range(1,35):
    t=m*m
    for a in range(0,t+1):
        d=t-a;n=a*d+1
        for b in divisors(n):
            mine.add((m,class_word((-a,-b,-(n//b),-d))))
print('my census',len(mine),'missing from tsv',len(mine-set(tsv)),'extra in tsv',len(set(tsv)-mine))
import pickle; pickle.dump(tsv,open('tsv.pkl','wb'))
# twins
for k,v in tsv.items():
    if v[0]=='OPEN': print(k,v)
