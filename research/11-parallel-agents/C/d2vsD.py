import sys,math,pickle,random; sys.path.insert(0,'/tmp/agents/C')
from jet2 import *
from scan2 import scan
import lib
F=pickle.load(open('/tmp/agents/C/fert.pkl','rb'))
rnd=random.Random(2); tot=[0,0]
for m,w,E,c,cp in rnd.sample([f for f in F if f[0]>=15],14):
    Z=[]
    scan(E,m,150,4,lambda e,N,cp,v: Z.append((e,N)) if v==0 else None)
    M=lib.Mof(E); real=sum(1 for e,N in Z if lib.Dc(E,m,M,e,N)[0].iszero())
    tot[0]+=len(Z); tot[1]+=real
    print(m,w,'zeros d2',len(Z),'dont D=0',real,flush=True)
print('total',tot)
