import sys,subprocess,pickle; sys.path.insert(0,'/tmp/agents/D')
from lib import *; from brute import sols
tsv=pickle.load(open('tsv.pkl','rb'))
import random; random.seed(3)
G=[k for k,v in tsv.items() if v[0]=='GIVES' and k[0]<=12]
pick=random.sample(G,12)
NM=60
for m,w in pick:
    for r in range(len(w)):
        E=Eof(w[r:]+w[:r])
        S=sols(E,NM)
        out=subprocess.run(['./s3',str(NM),'0'],input='0 %d %d %d %d %d\n'%(m,*E),capture_output=True,text=True).stdout.split()
        fN=int(out[2]); bN=min([s[1] for s in S],default=-1)
        badg=[s for s in S if s[2]!=m]
        print(m,w,r,'s3 first N',fN,'brute min N',bN,'#brute sols',len(S),'gcd!=m:',len(badg), 'OK' if fN==bN and not badg else '<<< DIFF')
