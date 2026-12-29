import sys,math,pickle; sys.path.insert(0,'/tmp/agents/C')
from jet2 import *
from scan2 import scan
F=pickle.load(open('/tmp/agents/C/fert.pkl','rb'))
NM=int(sys.argv[1]); EW=int(sys.argv[2])
for m,w,E,c,cp in F:
    if m<int(sys.argv[3]): continue
    Z=[];cnt=[0]
    def cb(e,N,cp,v):
        cnt[0]+=1
        if v==0: Z.append((e,N))
    scan(E,m,NM,EW,cb)
    print(m,w,'good',c,'adm',cnt[0],'d2zeros',len(Z),Z[:8],flush=True)
