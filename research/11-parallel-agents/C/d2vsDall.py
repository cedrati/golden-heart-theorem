import sys,math,pickle; sys.path.insert(0,'/tmp/agents/C')
from jet2 import *
from scan2 import scan
import lib
F=pickle.load(open('/tmp/agents/C/fert.pkl','rb'))
tot=[0,0]; bad=[]
for m,w,E,c,cp in F:
    Z=[]
    scan(E,m,int(sys.argv[1]),4,lambda e,N,cp,v: Z.append((e,N)) if v==0 else None)
    M=lib.Mof(E)
    for e,N in Z:
        r=lib.Dc(E,m,M,e,N)[0].iszero(); tot[0]+=1; tot[1]+=r
        if not r: bad.append((m,w,e,N))
print('fertiles: zeros de d2',tot[0],'dont vraies coincidences',tot[1],'faux positifs',bad[:10])
