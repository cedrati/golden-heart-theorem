import sys,pickle; sys.path.insert(0,'/tmp/agents/C')
from fam import *
out=pickle.load(open('/tmp/agents/C/farstart.pkl','rb'))
K=int(sys.argv[1]); B=int(sys.argv[2]); per=int(sys.argv[3]); which=sys.argv[4]
tot=0; ok=0; miss=[]
for N0,m,w,s in out:
    if which=='nosemi' and s>0: continue
    hit=False
    for i in range(len(w)):
        ww=w[i:]+w[:i]
        n,h=test(ww,per*len(w),K,B)
        if h: hit=True; break
    tot+=1; ok+=hit
    if not hit: miss.append((m,w))
print('K',K,'B',B,'classes',tot,'avec zero dans la famille',ok,'manquees',miss)
