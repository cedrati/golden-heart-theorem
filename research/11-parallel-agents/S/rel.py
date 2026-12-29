exec(open('/tmp/agents/S/lam.py').read().split("if __name__")[0])
idx=[l.rstrip('\n').split('\t') for l in open('/tmp/agents/S/idx.txt')]
def load(fn,i,lim):
    S=[]
    for l in open(fn):
        t=l.split()
        if t[0]=='S' and int(t[1])==i and int(t[3])<=lim: S.append((int(t[2]),int(t[3])))
    return S
def ginv(g): return (g[3],-g[1],-g[2],g[0])
def gof(e,N):
    g,x,y=egcd(e,N); return (e,-y,N,x)
def qden(g):  # lower-left entry of rho(g) as normalized tuple, and denominator
    R=rho(g); return R[2]
def tup2poly(t): return {k:v for k,v in enumerate(t) if v}
def divides(f,g):  # f | g as Laurent polys over Z? use rational check via sympy
    import sympy as sp
    u=sp.symbols('u')
    lo=min(g); G=sp.Poly(sum(v*u**(k-lo) for k,v in g.items()),u)
    F=sp.Poly(sum(v*u**k for k,v in tup2poly(f).items()),u)
    q,r=sp.div(G,F); return r.is_zero
if __name__=='__main__':
    fn,i,lim=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
    E=ast.literal_eval(idx[i][4]); m=int(idx[i][1])
    S=load(fn,i,lim)
    lams={c:lam(E,m,c) for c in S}
    L=sorted(set(lams.values()))
    for a in S[:6]:
        for b in S[:12]:
            if a==b: continue
            g=ginv(gof(*a)); r=imul(g,gof(*b))
            d=qden(r); same=lams[a]==lams[b]
            dv=[divides(l,d) for l in L]
            print(a,b,'sameλ' if same else 'diffλ','den',r[2],'λ|qden:',dv)
