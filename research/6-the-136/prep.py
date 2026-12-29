import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
import sys; sys.path[:0]=[_os.path.join(RES,'3-lambda'),_os.path.join(RES,'1-slope-and-core'),_os.path.join(RES,'2-heart')]; sys.argv=['x','1']
import os; os.chdir(_os.path.join(RES,'2-heart'))
exec(open('census_inf.py').read().split("NM=int")[0])
from slope import eq
import pickle
orb=lambda a,s:min(a%s,s-a%s,pow(a,-1,s),s-pow(a,-1,s))
D={}
for l in open(_os.path.join(RES,'6-the-136/data/solall.txt')):
    s,a,m=map(int,l.split())
    if s%m in (1,m-1): continue
    if gcd(a,s)==1 and gcd(a-m,s)==1 and eq(a,a-m,s): D.setdefault((s,orb(a,s),orb(a-m,s)),[]).append((s,a,m))
print('cas',len(D),Counter(v[0][2] for v in D.values()))
Gp=defaultdict(list)
for k,v in D.items():
    for r in v: Gp[ecls(E_of(r[1],r[1]-r[2],r[0]))].append((r,k))
print('classes E',len(Gp)); out=[]
f=open(_os.path.join(RES,'6-the-136/data/in.txt'),'w'); f.write("%d %d\n"%(C59.CU[0][0],C59.CU[1][0]))
for K,v in sorted(Gp.items(),key=lambda kv:-len(kv[1])):
    s,a,m=min(r for r,_ in v); g1=mul(mul(gam(a,s),Ti),Si); g2=gam(a-m,s); X1=tuple(p-q for p,q in zip(mul(g1,W),g2))
    com=all(mm(C59.X(g1,g2,0,uu),(uu[0],1,0,uu[1]))==mm((uu[0],1,0,uu[1]),C59.X(g1,g2,0,uu)) for uu in CU)
    M,t=X1[0],X1[1]; step=abs(M)//gcd(abs(M),abs(t)) if t else 1
    out.append((K,len({k for _,k in v}),s,a,m,M,t,step,com,g1,g2)); print('classe',K,'cas',len({k for _,k in v}),'graine',s,a,a-m,'X(1)',X1,'pas',step,'commute',com, 's ex',sorted({k[0] for _,k in v})[:7])
    f.write("%d %d %d %d %s\n"%(s,step,M,t," ".join(str(q) for x in (C59.X(g1,g2,0,uu) for uu in CU) for q in (x[0],x[1],x[3]))))
pickle.dump((out,dict(D)),open(_os.path.join(RES,'6-the-136/data/p.pkl'),'wb'))
