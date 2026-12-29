from tw import *
import ast,sys
from fractions import Fraction as Fr
idx=[l.rstrip('\n').split('\t') for l in open('idx.txt')]
sols={}
for l in open('sols.txt'):
    t=l.split()
    if t[0]=='S': sols.setdefault(int(t[1]),[]).append((int(t[2]),int(t[3])))
def inG(E,m,p):
    a,b,c,d=E; Ai=(a-1,b,c,d-1); adj=(d-1,-b,-c,a-1)
    q=imul(imul(Ai,p),adj)
    if any(t%(m*m) for t in q): return None
    q=tuple(t//(m*m) for t in q)
    for r in reps:
        M=Mmat(r,E)
        if not prop(mm(M,r.rho(p)),mm(r.rho(q),M)): return False
    return q
def egcd(a,b):
    if b==0: return (a,1,0) if a>=0 else (-a,-1,0)
    g,x,y=egcd(b,a%b); return g,y,x-(a//b)*y
def gmat(e,N):  # g with g.inf = e/N
    g,x,y=egcd(e,N); assert g==1
    # e*x+N*y=1 -> g=(e,-y;N,x)
    return (e,-y,N,x)
def par(e,N,k):
    g=gmat(e,N); gi=(g[3],-g[1],-g[2],g[0])
    return imul(imul(g,(1,k,0,1)),gi)
def act(A,v):
    e,N=v; x,y=A[0]*e+A[1]*N,A[2]*e+A[3]*N; g=gcd(x,y); 
    if y<0 or (y==0 and x<0): x,y=-x,-y
    return (x//g,y//g)
i=int(sys.argv[1]); _,m,w,st,E=idx[i]; E=ast.literal_eval(E); m=int(m)
a,b,c,d=E
for (e,N) in sols[i][:int(sys.argv[2])]:
    out=[]
    for name,pt in [('c',(e,N)),('Ec',act(E,(e,N))),('Rc',act((a-1,b,c,d-1),(e,N)))]:
        ks=[]
        for k in range(1,3*m*m+1):
            if inG(E,m,par(*pt,k)): ks.append(k); break
        out.append((name,pt,ks[:3]))
    print(out,flush=True)
