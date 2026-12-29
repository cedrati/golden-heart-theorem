import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
import sys,re,random; sys.argv=['x','1']
exec(open('census_inf.py').read().split("res={}; st=Counter()")[0])
random.seed(31337)
def g(e,N): d=pow(e,-1,N); return (e,(e*d-1)//N,N,d)
iv=lambda M:(M[3],-M[1]%P,-M[2]%P,M[0])
seeds={}
for key,L in Cn.items():
    for r in sorted(L,key=lambda r:abs(r['m'])):
        v=G[ecls(E_of(r['a'],r['b'],r['s']))]; r0=min(v,key=lambda r:(r['s'],r['a']))
        g1=mul(mul(gam(r0['a'],r0['s']),Ti),Si); g2=gam(r0['b'],r0['s']); X1=tuple(p-q for p,q in zip(mul(g1,W),g2))
        if X1[2] or X1[0]!=X1[3] or X1[0]==0: continue
        seeds.setdefault((r0['s'],X1[0],X1[1]),(g1,g2)); break
U=[]
for _ in range(2):
    u=random.randrange(3,P); ui=pow(u,P-2,P); U.append((u,ui,pow((u-ui)%P,P-2,P)))
ok=bad=0
for l in open(_os.path.join(RES,'7-every-class/data/out.txt')):
    m=re.match(r's (\d+) m (-?\d+) pas (\d+) : (-?\d+)/(\d+)',l)
    if not m: continue
    s,M,st,e,N=map(int,m.groups()); good=False
    for (S,MM,t),(g1,g2) in seeds.items():
        if S!=s or MM!=M: continue
        f=Fr(e,N)+Fr(t,M)
        if f.denominator!=N: continue
        r=True
        for uu in U:
            T=(uu[0],1,0,uu[1]); X=C59.X(g1,g2,0,uu); A,B=rho(g(e,N),uu),rho(g(f.numerator,N),uu)
            PA,PB=mm(mm(A,T),iv(A)),mm(mm(B,T),iv(B)); r&= mm(X,PA)==mm(PB,X) and mm(X,T)==mm(T,X) and PA!=PB
        good|=r
    ok+=good; bad+=not good
print('verifies',ok,'echecs',bad)
