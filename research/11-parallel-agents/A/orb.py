exec(open('/tmp/agents/A/base.py').read())
import sys
def ev(f,r,p):  # f pari rational function in q, r int mod p
    n=pari.numerator(f); d=pari.denominator(f)
    a=int(pari.lift(pari.subst(n,'q',pari.Mod(r,p)))); b=int(pari.lift(pari.subst(d,'q',pari.Mod(r,p))))
    return a*pow(b,-1,p)%p
INF='inf'
def pt(v,p):
    a,b=v[0]%p,v[1]%p
    if a==0 and b==0: return None
    if b==0: return INF
    return a*pow(b,-1,p)%p
def orbit(r,p):
    # T': z->q(z+1), S': z->-q/z  on P1(F_p)
    seen={INF}; st=[INF]
    def T(z): return INF if z==INF else r*(z+1)%p
    def S(z):
        if z==INF: return 0
        if z==0: return INF
        return (-r*pow(z,-1,p))%p
    while st:
        z=st.pop()
        for y in (T(z),S(z)):
            if y not in seen: seen.add(y); st.append(y)
    return seen
def roots(h,p):
    return [int(pari.lift(t)) for t in pari.polrootsmod(h,p)]
def test(m,w,PMAX=3000,verbose=False):
    E,N,hs=setup(m,w); res=[]
    for ih,h in enumerate(hs):
        bad=[];cnt=0;nontrans=0
        for p in pari.primes(PMAX):
            p=int(p)
            if p<3: continue
            for r in roots(h,p):
                A=[[ev(N[i][j],r,p) for j in (0,1)] for i in (0,1)]
                if all(A[i][j]==0 for i in (0,1) for j in (0,1)): continue
                ker=pt((A[0][1],-A[0][0]) if (A[0][0] or A[0][1]) else (A[1][1],-A[1][0]),p)
                img=pt((A[0][0],A[1][0]) if (A[0][0] or A[1][0]) else (A[0][1],A[1][1]),p)
                O=orbit(r,p); cnt+=1
                if len(O)<p+1: nontrans+=1
                kin=ker in O; iin=img in O
                if not (kin and iin): bad.append((p,r,len(O),kin,iin))
        res.append((ih,cnt,nontrans,bad))
    return res
if __name__=='__main__':
    for w in sys.argv[2:]:
        print(w,test(int(sys.argv[1]),tuple(map(int,w.split(','))),int(sys.argv[1+0]) and 2000),flush=True)
