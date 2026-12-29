import sys,math,random; sys.path.insert(0,'/tmp/agents/C')
from lib import *
from delta import adm
from flint import fmpz_poly
from collections import Counter
DV=fmpz_poly([1,0,-2,0,1])*fmpz_poly([1,0,1])
def check(w,NM):
    E=Eof(w); m=math.isqrt(-E[0]-E[3]); M=Mof(E); C=Counter(); ex=[]
    for e,N,cp in adm(E,m,NM,4):
        D,_=Dc(E,m,M,e,N)
        if D.iszero(): C['zero']+=1; continue
        q,r=divmod(D.p,DV)
        if r!=0: C['nondiv']+=1; ex.append(('nondiv',e,N)); continue
        s=set((x>0)-(x<0) for x in q.coeffs() if x)
        if len(s)==1: C['pos']+=1
        else: C['mixte']+=1; ex.append((e,N,cf(e,N)))
    return C,ex
if __name__=='__main__':
    if sys.argv[1]=='one':
        w=tuple(map(int,sys.argv[2].split())); print(w,check(w,int(sys.argv[3])))
    else:
        rows=readtsv(BASE+'classes.tsv'); rnd=random.Random(int(sys.argv[3]))
        sel=rnd.sample([r for r in rows if int(r[0])>=10],int(sys.argv[2]))
        T=Counter()
        for m,w,st,rs in sel:
            w=tuple(map(int,w.split())); C,ex=check(w,int(sys.argv[4]))
            T[st,'mixte' if C['mixte'] else 'ok']+=1
            print(st,m,w,dict(C),ex[:3],flush=True)
        print(T)
