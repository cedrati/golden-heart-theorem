# Stallings-type graphs for subgroups of PSL2(Z) = <a> * <b>, a=S (order 2), b=ST (order 3), T=ab
import sys
def mat2word(g):
    a,b,c,d=g; w=[]
    def Tpow(q):
        return ['a','b']*q if q>0 else ['B','a']*(-q)
    while c!=0:
        q=a//c; w+=Tpow(q)+['a']; a,b,c,d=c,d,-(a-q*c),-(b-q*d)
    if a<0: b=-b
    w+=Tpow(b)
    return reduce_(w)
def reduce_(w):
    out=[]
    for x in w:
        out.append(x)
        while True:
            if len(out)>=2 and out[-1]=='a' and out[-2]=='a': out.pop();out.pop(); continue
            if len(out)>=2 and {out[-1],out[-2]}=={'b','B'}: out.pop();out.pop(); continue
            if len(out)>=2 and out[-1]==out[-2]=='b': out.pop();out.pop();out.append('B'); continue
            if len(out)>=2 and out[-1]==out[-2]=='B': out.pop();out.pop();out.append('b'); continue
            break
    return out
class Graph:
    def __init__(s):
        s.A={}; s.Bf={}; s.Bb={}; s.n=1; s.par=[0]
    def new(s):
        s.par.append(s.n); s.n+=1; return s.n-1
    def f(s,x):
        while s.par[x]!=x: s.par[x]=s.par[s.par[x]]; x=s.par[x]
        return x
    def setA(s,u,v):
        s.pend.append(('A',u,v))
    def addword(s,w):
        # closed loop at 0 reading w
        s.pend=[]
        v=0
        for i,x in enumerate(w):
            last=(i==len(w)-1)
            t=0 if last else s.new()
            if x=='a': s.pend.append(('A',v,t))
            elif x=='b': s.pend.append(('B',v,t))
            else: s.pend.append(('B',t,v))
            v=t
        s.process()
    def process(s):
        merges=[]
        while s.pend or merges:
            while s.pend:
                k,u,v=s.pend.pop(); u,v=s.f(u),s.f(v)
                if k=='A':
                    for x,y in ((u,v),(v,u)):
                        if x in s.A and s.f(s.A[x])!=y: merges.append((s.f(s.A[x]),y))
                        else: s.A[x]=y
                else:
                    if u in s.Bf and s.f(s.Bf[u])!=v: merges.append((s.f(s.Bf[u]),v))
                    elif v in s.Bb and s.f(s.Bb[v])!=u: merges.append((s.f(s.Bb[v]),u))
                    else:
                        s.Bf[u]=v; s.Bb[v]=u
            while merges and not s.pend:
                x,y=merges.pop(); x,y=s.f(x),s.f(y)
                if x==y: continue
                if x<y: x,y=y,x
                s.par[x]=y
                # move edges of x onto y
                if x in s.A: s.pend.append(('A',y,s.A.pop(x)))
                if x in s.Bf: s.pend.append(('B',y,s.Bf.pop(x)))
                if x in s.Bb: s.pend.append(('B',s.Bb.pop(x),y))
            # clean stale keys
            if not s.pend and not merges:
                s.normalize()
                s.complete_triangles()
    def normalize(s):
        A={};Bf={};Bb={}
        for x,y in s.A.items(): A[s.f(x)]=s.f(y)
        for x,y in s.Bf.items(): Bf[s.f(x)]=s.f(y)
        for x,y in s.Bb.items(): Bb[s.f(x)]=s.f(y)
        s.A,s.Bf,s.Bb=A,Bf,Bb
    def complete_triangles(s):
        # ensure b^3 = id: for each v with Bf, follow
        changed=False
        for v in list(s.Bf):
            v=s.f(v); w=s.f(s.Bf[v])
            x=s.Bf.get(w)
            if x is None:
                x=s.new(); s.pend.append(('B',w,x)); changed=True
            else:
                x=s.f(x)
            y=s.Bf.get(x)
            if y is None or s.f(y)!=v:
                s.pend.append(('B',x,v)); changed=True
        if changed: s.process()
    def read(s,w,v=0):
        for x in w:
            v=s.f(v)
            if x=='a': v=s.A.get(v)
            elif x=='b': v=s.Bf.get(v)
            else: v=s.Bb.get(v)
            if v is None: return None
        return s.f(v)
    def verts(s):
        return {s.f(x) for x in range(s.n)}
    def parabolic_loops(s):
        out=[]
        for v in s.verts():
            seen={}; x=v; k=0; ok=True
            while True:
                x=s.A.get(x); 
                if x is None: ok=False;break
                x=s.Bf.get(s.f(x))
                if x is None: ok=False;break
                x=s.f(x); k+=1
                if x==v: out.append((v,k)); break
                if k>len(s.verts())+2: ok=False; break
        return out
    def elliptic(s):
        return [v for v in s.verts() if s.A.get(v)==v or s.Bf.get(v)==v]
def build(gens):
    G=Graph()
    for g in gens: G.addword(mat2word(g))
    return G
if __name__=='__main__':
    gens=[tuple(map(int,x.split(','))) for x in sys.argv[1:]]
    G=build(gens)
    V=G.verts()
    print('vertices',len(V),'A-edges',len(G.A)//1,'B',len(G.Bf))
    print('parabolic loops (vertex,k):',G.parabolic_loops()[:10])
    print('elliptic vertices',G.elliptic()[:5])
