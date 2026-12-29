import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
# Certificats EXACTS (polynomes de Laurent entiers, lib.py de la note 50) sur un echantillon tire au hasard, x=0..6
import sys,random; sys.path.insert(0,_os.path.join(RES,'0-shared/doree'))
exec(open('rule.py').read().split("for p,NM in ((3,460)")[0])
import importlib.util
sp=importlib.util.spec_from_file_location('L50',_os.path.join(RES,'0-shared/doree/lib.py')); L50=importlib.util.module_from_spec(sp); sp.loader.exec_module(L50)
def ex(p,N,r,x):
    l1=r+N*(p-2)//p
    if not 0<l1<N or gcd(l1,N)>1: return None
    ML,MR=mat(flanks(N,l1)[0]),mat(cf(N,r))
    X=mul(mul(ML,mat([x+p-1,1,x])),MR);Y=mul(mul(ML,mat([x,x+p+1])),MR); s=X[0]; assert s==Y[0]
    a,b=X[2]%s,Y[2]%s; sh=lambda A:L50.sc(A,1,-1)
    return any(L50.L(L50.Jon(c,s))==L50.L(sh(L50.Sig(d,s))) for c,d in ((a,b),(s-a,s-b)))
random.seed(57); import time
for p,NM in ((3,240),(4,320),(5,400),(6,500),(7,520)):
    yes=[];no=[]
    for N in range(p,NM,p):
        for r in range(1,N):
            if gcd(r,N)>1 or not 0<r+N*(p-2)//p<N or gcd(r+N*(p-2)//p,N)>1: continue
            (yes if inorb(N//p,r-N//p,p) else no).append((N,r))
    Y=random.sample(yes,min(20,len(yes))); Z=random.sample(no,20)
    oky=sum(ex(p,N,r,x) for N,r in Y for x in range(7)); okn=0;part=0
    for N,r in Z:
        v=[ex(p,N,r,x) for x in range(7)]; okn+=not any(v); part+=any(v)
    print('p',p,'candidats predits oui/non',len(yes),len(no),'| exacts:',oky,'/',7*len(Y),'| non: aucun x ne marche',okn,'/',len(Z),'un x marche',part,flush=True)
