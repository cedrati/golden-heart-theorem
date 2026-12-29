import sys,subprocess,pickle; sys.path.insert(0,'/tmp/agents/C')
from lib import *
rows=readtsv(BASE+'classes.tsv')
inp=[];meta=[]
for m,w,st,r in rows:
    if st!='GIVES': continue
    w=tuple(map(int,w.split())); E=Eof(w); m=int(m); assert -(E[0]+E[3])==m*m
    inp.append("%d %d %d %d %d %d\n"%(len(meta),m,*E)); meta.append((m,w,E))
p=subprocess.run(['nice','-n','10','/tmp/adn/s3','400','0'],input=''.join(inp),capture_output=True,text=True)
res={}
for l in p.stdout.split('\n'):
    if not l.strip(): continue
    i,e,N,cnt=map(int,l.split()); res[i]=(e,N)
out=[]; bad=0
for i,(m,w,E) in enumerate(meta):
    e,N=res[i]
    if N<0: print('none',m,w); continue
    M=Mof(E); D,cp=Dc(E,m,M,e,N)
    ok= D is not None and D.iszero()
    if not ok: bad+=1; print('PAS NUL',m,w,e,N,D)
    out.append((m,w,E,(e,N),cp))
print(len(out),'bad',bad)
pickle.dump(out,open('/tmp/agents/C/fert.pkl','wb'))
