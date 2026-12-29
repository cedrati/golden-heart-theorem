import sys,math,random; sys.path.insert(0,'/tmp/agents/C')
from jet2 import *
from scan2 import adm_res
from collections import Counter
def d2c(E,m,M,e,N):
    v,cp=d2(E,m,M,e,N)
    if cp is None: return None
    a=(E[0]-1)*e+E[1]*N
    s=1 if a//m==cp[0] else -1
    return s*v
def signs(w,NM,EW=4):
    E=Eof(w); m=math.isqrt(-E[0]-E[3]); M=Mj(E); res=adm_res(E,m); C=Counter(); mn=None
    for N in range(1,NM+1):
        for er in res[N%m]:
            lo=-EW*N; e0=lo+((er-lo)%m)
            for e in range(e0,EW*N+1,m):
                if gcd(e,N)!=1: continue
                v=d2c(E,m,M,e,N)
                if v is None: continue
                C[(v>0)-(v<0)]+=1
                if v and (mn is None or abs(v)<abs(mn[0])): mn=(v,e,N)
    return C,mn
if __name__=='__main__':
    rows=readtsv(BASE+'classes.tsv'); rnd=random.Random(5)
    neg=[r for r in rows if r[2]=='NONE' and r[3]!='ideal' and 20<=int(r[0])<=31]
    sel=[r for r in rows if r[2]=='OPEN' or r[3]=='ideal']+rnd.sample([r for r in rows if r[2]=='GIVES' and int(r[0])>=20],10)+rnd.sample(neg,12)
    for m,w,st,rs in sel:
        w=tuple(map(int,w.split())); C,mn=signs(w,int(sys.argv[1]))
        print(st,rs,m,w,dict(C),'min|d2|',mn,flush=True)
