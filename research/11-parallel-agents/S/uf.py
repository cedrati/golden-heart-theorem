import ast,sys
from math import gcd
idx=[l.rstrip('\n').split('\t') for l in open('idx.txt')]
sols={}
for l in open('sols.txt'):
    t=l.split()
    if t[0]=='S': sols.setdefault(int(t[1]),[]).append((int(t[2]),int(t[3])))
def egcd(a,b):
    if b==0: return (a,1,0) if a>=0 else (-a,-1,0)
    g,x,y=egcd(b,a%b); return g,y,x-(a//b)*y
def par(e,N):
    g,x,y=egcd(e,N); # e x + N y = 1 ; g=(e,-y;N,x); g T g^-1 = I + (e,N)^T (-N, e)
    return (1-e*N, e*e, -N*N, 1+e*N)
def act(A,v):
    e,N=v; x,y=A[0]*e+A[1]*N,A[2]*e+A[3]*N; g=gcd(x,y)
    if y<0 or (y==0 and x<0): x,y=-x,-y
    return (x//g,y//g)
def inv(A): 
    d=A[0]*A[3]-A[1]*A[2]; return (A[3]*d,-A[1]*d,-A[2]*d,A[0]*d)
NB,WB=3000,3
def inwin(v): return 0<=v[1]<=NB and abs(v[0])<=WB*v[1] if v[1]>0 else v[1]==0
def run(i,ngen=40):
    E=ast.literal_eval(idx[i][4]); S=sols.get(i,[]); Sset=set(S)
    gens=[E,inv(E)]
    for c in sorted(S,key=lambda v:v[1])[:ngen]:
        P=par(*c); gens+= [P,inv(P)]
    par_={c:c for c in S}
    def f(x):
        while par_[x]!=x: par_[x]=par_[par_[x]]; x=par_[x]
        return x
    bad=0; chk=0
    for c in S:
        for A in gens:
            d=act(A,c)
            if inwin(d):
                chk+=1
                if d not in Sset: bad+=1
                else: par_[f(c)]=f(d)
    comps={}
    for c in S: comps.setdefault(f(c),[]).append(c)
    reps=sorted([min(v,key=lambda z:z[1]) for v in comps.values()],key=lambda z:z[1])
    return len(S),chk,bad,len(comps),reps[:8]
for i in map(int,sys.argv[1:]):
    print(i,idx[i][1],idx[i][2],run(i),flush=True)
