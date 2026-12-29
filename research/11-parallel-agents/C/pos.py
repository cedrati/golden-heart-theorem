import sys,math; sys.path.insert(0,'/tmp/agents/C')
from lib import *
from delta import adm
from flint import fmpz_poly
from collections import Counter
divs={'(u-1)^2':fmpz_poly([1,-2,1]),'(u^2-1)^2':fmpz_poly([1,0,-2,0,1]),'(u^2-1)^2(u^2+1)':fmpz_poly([1,0,-2,0,1])*fmpz_poly([1,0,1]),'(u-1)^2(u^2+1)':fmpz_poly([1,-2,1])*fmpz_poly([1,0,1])}
for w in [tuple(map(int,sys.argv[1].split()))]:
    E=Eof(w); m=math.isqrt(-E[0]-E[3]); M=Mof(E); C=Counter(); ex=[]
    for e,N,cp in adm(E,m,int(sys.argv[2]),4):
        D,_=Dc(E,m,M,e,N)
        if D.iszero(): continue
        for nm,d in divs.items():
            q,r=divmod(D.p,d)
            if r!=0: C[nm,'nondiv']+=1; continue
            cs=[int(x) for x in q.coeffs()]
            s=set((x>0)-(x<0) for x in cs if x)
            C[nm,len(s)==1]+=1
            if nm=='(u^2-1)^2(u^2+1)' and len(s)>1 and len(ex)<3: ex.append(((e,N),cs[:12]))
    print(w,dict(C)); print(ex)
