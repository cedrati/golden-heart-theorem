import sys,subprocess,random; sys.path.insert(0,'/tmp/agents/D')
from lib import *
from math import gcd
random.seed(11)
def frac_apply(g,e,N): return (g[0]*e+g[1]*N, g[2]*e+g[3]*N)
def run(E,m,NM):
    o=subprocess.run(['./s3',str(NM),'0'],input='0 %d %d %d %d %d\n'%(m,*E),capture_output=True,text=True).stdout.split()
    return int(o[1]),int(o[2]),int(o[3])
tests=[(6,(1,5,5),2),(10,(1,2,6,1,3),1),(27,(1,1,1,1,2,2,2,2,3),0),(28,(1,4,8,3,5),0)]
for m,w,r in tests:
    E=Eof(w[r:]+w[:r]); e0,N0,_=run(E,m,200)
    for trial in range(4):
        # random g with large entries: g^{-1} c0 has big denominator, inside window
        while True:
            c=random.randrange(2000,9000); d=random.randrange(-3*c,3*c)
            if gcd(c,d)!=1: continue
            # g = (a,b;c,d), det 1
            gg,x,y=egcd(d,c)  # d x + c y = 1 -> a=x, b=-y : a d - b c = x d + y c =1
            g=(x*gg,-y*gg,c,d)
            gi=iinv(g)
            pe,pN=frac_apply(gi,e0,N0)
            if pN<0: pe,pN=-pe,-pN
            if pN>0 and abs(pe)<=3*pN and pN<12000: break
        Ep=imul(imul(gi,E),g)
        fe,fN,cnt=run(Ep,m,pN+5)
        # map found back to E and check it is a genuine sol of E via exact brute test at that c
        status='FOUND planted' if (fe,fN)==(pe,pN) else ('found other, smaller N' if 0<=fN<pN else ('MISSED' if fN<0 else 'other'))
        print(m,w,'rot',r,'orig sol',(e0,N0),'planted',(pe,pN),'found',(fe,fN),status,'maxE',max(map(abs,Ep)),flush=True)
