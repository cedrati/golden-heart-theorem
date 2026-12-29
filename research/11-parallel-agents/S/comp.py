import ast,sys
from math import gcd
idx=[l.rstrip('\n').split('\t') for l in open('/tmp/agents/S/idx.txt')]
def load(fn):
    sols={}
    for l in open(fn):
        t=l.split()
        if t[0]=='S': sols.setdefault(int(t[1]),[]).append((int(t[2]),int(t[3])))
    return sols
def act(A,v):
    e,N=v; x,y=A[0]*e+A[1]*N,A[2]*e+A[3]*N; g=gcd(x,y)
    if y<0 or (y==0 and x<0): x,y=-x,-y
    return (x//g,y//g)
def inv(A):
    d=A[0]*A[3]-A[1]*A[2]; return (A[3]*d,-A[1]*d,-A[2]*d,A[0]*d)
def comps(i,S,NB):
    E=ast.literal_eval(idx[i][4]); Sset=set(S); par={c:c for c in S}
    def f(x):
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    def U(a,b): par[f(a)]=f(b)
    nedge=0
    for c in S:
        for A in (E,inv(E)):
            d=act(A,c)
            if d in Sset: U(c,d); nedge+=1
        e,N=c
        for c2 in S:
            if c2==c: continue
            e2,N2=c2; D=e*N2-N*e2
            if N2==0:
                # parabolic at inf: (e,N)->(e+kD..)? P_inf=T: e->e+k N
                continue
            step=D*N2
            # k range with |N-k*step|<=NB
            klo=(N-NB)//step if step>0 else (N+NB)//step
            khi=(N+NB)//step if step>0 else (N-NB)//step
            lo,hi=min(klo,khi)-1,max(klo,khi)+1
            for k in range(lo,hi+1):
                if k==0: continue
                d=(e-k*D*e2,N-k*D*N2)
                if d[1]<0 or (d[1]==0 and d[0]<0): d=(-d[0],-d[1])
                if d in Sset: U(c,d); nedge+=1
    C={}
    for c in S: C.setdefault(f(c),[]).append(c)
    return sorted([sorted(v,key=lambda z:z[1]) for v in C.values()],key=lambda v:v[0][1]),nedge
if __name__=='__main__':
    sols=load(sys.argv[1]); NB=int(sys.argv[2])
    for i in map(int,sys.argv[3:]):
        S=sols.get(i,[])
        C,ne=comps(i,S,NB)
        print(i,idx[i][1],idx[i][2],len(S),'edges',ne,'comps',len(C),[ (v[0],len(v)) for v in C][:10],flush=True)
