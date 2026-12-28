# p=1 : paires (g, T^-1 g) ; les (s,a,b) normalises sont-ils exactement la famille doree s | a^2+a-1 ?
import random
from bfs_lean import wA,wB,mi,exact,norm_n
random.seed(3); got=set(); bad=0; nn=0; gold=0
def rw():
    w=[]
    for _ in range(random.randint(1,6)): w+=[('T',random.randint(-4,4)),('S',1)]
    return w
for _ in range(30000):
    g=rw(); gp=[('T',-1)]+g
    A0=wA(1,g,gp);B0=wB(1,g,gp); s=mi(A0)[2]
    if s<0: A0=[('S',2)]+A0;B0=[('S',2)]+B0; s=-s
    if s<4 or s>5000: continue
    n=norm_n(A0); A=[('T',-n)]+A0+[('T',-n)]; B=[('T',-n)]+B0+[('T',n)]
    MA,MB=mi(A),mi(B); a,b=MA[0]%s,MB[0]%s
    nn+= not(0<MB[3]<s); bad+= not exact(A,B)
    got.add((s,a,((a*a+a-1)%s==0 and (a-b)%s==1) or ((a*a-a-1)%s==0 and (b-a)%s==1)))
print('paires',len(got),'non exactes',bad,'B non normalise',nn,'non dorees',[t for t in got if not t[2]]); got={t[:2] for t in got}
allg={(s,a) for s in range(4,400) for a in range(1,s) if (a*a+a-1)%s==0 or (a*a-a-1)%s==0}
print('famille doree s<400 :',len(allg),'atteintes',len(allg&got))
