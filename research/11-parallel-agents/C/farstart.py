import sys,subprocess,math; sys.path.insert(0,'/tmp/agents/C')
from lib import *
from semicount import nadm
rows=readtsv(BASE+'classes.tsv')
inp=[];meta=[]
for m,w,st,r in rows:
    if st!='GIVES': continue
    w=tuple(map(int,w.split())); m=int(m)
    for i in range(len(w)):
        E=Eof(w[i:]+w[:i]); inp.append("%d %d %d %d %d %d\n"%(len(meta),m,*E))
    meta.append((m,w))
own=[]
for i,(m,w) in enumerate(meta): own+= [i]*len(w)
p=subprocess.run(['nice','-n','10','/tmp/adn/s3','3000','0'],input=''.join(inp),capture_output=True,text=True)
best={}
for j,l in enumerate(p.stdout.split('\n')):
    if not l.strip(): continue
    a=list(map(int,l.split())); i=a[0]
    if a[2]>=0: best[i]=min(best.get(i,10**9),a[2])
out=[]
for i,(m,w) in enumerate(meta):
    s=sum(nadm(w[k:]+w[:k]) for k in range(len(w)))
    out.append((best.get(i),m,w,s))
out.sort(key=lambda t:-(t[0] if t[0] is not None else 10**9))
for t in out[:30]: print(t)
import pickle; pickle.dump(out,open("/tmp/agents/C/farstart.pkl","wb"))
import statistics
A=[t[0]/t[1] for t in out if t[3]==0 and t[0] is not None]; B=[t[0]/t[1] for t in out if t[3]>0 and t[0] is not None]
print('N/m sans semi admissible: med %.1f max %.1f n=%d ; avec: med %.1f max %.1f n=%d'%(statistics.median(A),max(A),len(A),statistics.median(B),max(B),len(B)))
