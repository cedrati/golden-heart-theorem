exec(open('/tmp/agents/A/orb.py').read().split("if __name__")[0])
import itertools
def Tz(z,r,p): return INF if z==INF else r*(z+1)%p
def Sz(z,r,p):
    if z==INF: return 0
    if z==0: return INF
    return (-r*pow(z,-1,p))%p
def jorbit(rs,p):
    s0=tuple(INF for _ in rs); seen={s0}; st=[s0]
    while st:
        z=st.pop()
        for y in (tuple(Tz(a,r,p) for a,r in zip(z,rs)),tuple(Sz(a,r,p) for a,r in zip(z,rs))):
            if y not in seen: seen.add(y); st.append(y)
    return seen
def kerpt(N,r,p):
    A=[[ev(N[i][j],r,p) for j in (0,1)] for i in (0,1)]
    if all(A[i][j]==0 for i in (0,1) for j in (0,1)): return 'zero'
    return pt((A[0][1],-A[0][0]) if (A[0][0] or A[0][1]) else (A[1][1],-A[1][0]),p)
def run(m,w,PMAX=120,xbar=0):
    E,N,hs=setup(m,w); X=hs[xbar]; Xo=hs[1-xbar]; out=[]
    for p in pari.primes(PMAX):
        p=int(p)
        if p<3: continue
        R1=roots(X,p); R2=[r for r in roots(Xo,p) if r not in R1]
        L=[(r,'xb',kerpt(N,r,p)) for r in R1]+[(r,'x',kerpt(N,r,p)) for r in R2]
        L=[t for t in L if t[2]!='zero']
        for a,b in itertools.combinations(L,2):
            O=jorbit((a[0],b[0]),p)
            def ok(z,t): return z==t[2] if t[1]=='xb' else z!=t[2]
            good=any(ok(z[0],a) and ok(z[1],b) for z in O)
            if len(O)<(p+1)**2 or not good:
                out.append((p,a,b,len(O),(p+1)**2,good))
    return out
if __name__=='__main__':
    m=int(sys.argv[1]); xb=int(sys.argv[2])
    for w in sys.argv[3:]:
        r=run(m,tuple(map(int,w.split(','))),int(sys.argv[0+0] and 120),xb)
        print(w,'xbar=',xb,'nonfull',len(r),'BAD',[t for t in r if not t[5]],flush=True)
        for t in r[:6]: print('  ',t)
