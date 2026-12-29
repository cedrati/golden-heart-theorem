import sys
exec(open('/tmp/agents/S/mitm.py').read().split("\nif __name__=='__main__'")[0])
exec(open('/tmp/agents/S/recon.py').read().split("w1,w2=sys.argv")[0])
from math import gcd
def soltest(E,m,e,N):
    a,b,c_,d=E
    p_=(a-1)*e+b*N; q_=c_*e+(d-1)*N
    if p_%m or q_%m: return 'nocong'
    p_//=m; q_//=m
    if gcd(p_,q_)!=1: return 'gcd'
    PR0=(1<<61)-1; tw.PR=PR0
    for u in (123456789123456789%PR0, 987654321987654321%PR0):
        R=tw.Rep(u); M=tw.Mmat(R,E)
        g1=gof(e,N); g2=gof(p_,q_)
        A=R.rho(g1); Bm_=R.rho(g2)
        x=(M[0]*A[0]+M[1]*A[2])%PR0; y=(M[2]*A[0]+M[3]*A[2])%PR0
        if (x*Bm_[2]-y*Bm_[0])%PR0: return False
    return True
def egcd(a,b):
    if b==0: return (a,1,0) if a>=0 else (-a,-1,0)
    g,x,y=egcd(b,a%b); return g,y,x-(a//b)*y
def gof(e,N):
    g,x,y=egcd(e,N); return (e,-y,N,x)
idx=[l.rstrip('\n').split('\t') for l in open('/tmp/agents/S/idx.txt')]
i=int(sys.argv[1]); nmax=int(float(sys.argv[2])); hj=int(sys.argv[3])
E=ast.literal_eval(idx[i][4]); m=int(idx[i][1])
c0,hs=halves_of(E); h=hs[hj][0]
p,data=setup(E,h); us=[R.u for R,k in data]
xi=tuple(INF if k[1]%p==0 else k[0]*pow(k[1],p-2,p)%p for R,k in data)
A,Bm=mk(p,us)
S1=bfs(xi,A,Bm,nmax); S2=bfs((INF,INF),A,Bm,nmax)
common=[z for z in S1 if z in S2]
cs={}
for z in common:
    w1=path(S1,z); w2=path(S2,z)
    g=mul(inv(prod(w1)),prod(w2)); e,N=g[0],g[2]
    if N<0 or (N==0 and e<0): e,N=-e,-N
    cs[(e,N)]=len(w1)+len(w2)
from collections import Counter
C=Counter()
res=[]
for (e,N),L in sorted(cs.items(),key=lambda t:t[1]):
    s=soltest(E,m,e,N); C[s]+=1; res.append(((e,N),L,s))
print(i,'half',hj,'common',len(common),'distinct c',len(cs),dict(C))
for r in res[:15]: print('  ',r[0][0],'/',r[0][1],'len',r[1],r[2])
