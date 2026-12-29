import sys,subprocess,pickle; sys.path.insert(0,'/tmp/agents/D')
from lib import *
tsv=pickle.load(open('tsv.pkl','rb'))
inp=[];own=[]
for (m,w),v in sorted(tsv.items()):
    if v[0]!='GIVES': continue
    for r in range(len(w)):
        inp.append('%d %d %d %d %d %d\n'%(len(own),m,*Eof(w[r:]+w[:r]))); own.append((m,w,r))
o=subprocess.run(['./s3','600','0'],input=''.join(inp),capture_output=True,text=True).stdout.strip().split('\n')
best={}; allr={}
for l in o:
    i,e,N,c=map(int,l.split()); m,w,r=own[i]
    allr.setdefault((m,w),[]).append(N)
for k,L in allr.items():
    f=[N for N in L if N>=0]; best[k]=(min(f) if f else None, max(f) if len(f)==len(L) else None, L)
miss=[k for k,v in best.items() if v[0] is None]
print('classes',len(best),'no sol <=600 in any rotation:',miss)
rat=sorted(((v[0]/k[0],k,v[2]) for k,v in best.items() if v[0] is not None),reverse=True)
for x in rat[:15]: print(round(x[0],2),x[1],'per-rotation first N:',x[2])
# worst over rotations (max over rotations of first N)
rat2=sorted((max(N if N>=0 else 10**9 for N in v[2])/k[0],k,v[2]) for k,v in best.items())[::-1]
print('worst rotation:'); 
for x in rat2[:8]: print(round(x[0],2),x[1],x[2])
pickle.dump(best,open('minsol.pkl','wb'))
