# test: sol  <=>  [c]_u0 = ker M(u0) for roots u0 of lambda (mod a big prime)
import sys,ast,random
from math import gcd
sys.argv_save=sys.argv
exec(open('/tmp/agents/S/lam.py').read().split("if __name__")[0])
import tw
def polymod_roots(f,p):
    # f list of coeffs low->high mod p; return roots via gcd(x^p-x,f) then splitting
    def trim(a):
        while a and a[-1]%p==0: a.pop()
        return a
    def pmulm(a,b):
        r=[0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%p
        return trim(r)
    def pmod(a,b):
        a=a[:]; inv=pow(b[-1],p-2,p)
        while len(a)>=len(b):
            c=a[-1]*inv%p; s=len(a)-len(b)
            for i,y in enumerate(b): a[s+i]=(a[s+i]-c*y)%p
            trim(a)
        return a
    def pgcd(a,b):
        while b: a,b=b,pmod(a,b)
        return a
    def ppow(base,e,mod):
        r=[1]; b=pmod(base,mod)
        while e:
            if e&1: r=pmod(pmulm(r,b),mod)
            b=pmod(pmulm(b,b),mod); e>>=1
        return r
    f=trim([x%p for x in f])
    xp=ppow([0,1],p,f); xp=xp+[0]*(2-len(xp)) if len(xp)<2 else xp
    g=xp[:]; 
    while len(g)<2: g.append(0)
    g[1]=(g[1]-1)%p; trim(g)
    h=pgcd(f,g)
    roots=[]
    def split(h):
        if len(h)<=1: return
        if len(h)==2: roots.append((-h[0])*pow(h[1],p-2,p)%p); return
        while True:
            a=random.randrange(p)
            t=ppow([a,1],(p-1)//2,h); t=t+[0]*(1-len(t)) if not t else t
            t=t[:]; t[0]=(t[0]-1)%p; trim(t)
            d=pgcd(h,t)
            if 1<len(d)<len(h):
                inv=pow(d[-1],p-2,p); d=[x*inv%p for x in d]
                split(d)
                # quotient
                q=h[:]; # divide h by d
                out=[0]*(len(h)-len(d)+1); q=h[:]
                for s in range(len(h)-len(d),-1,-1):
                    c=q[s+len(d)-1]; out[s]=c
                    for i,y in enumerate(d): q[s+i]=(q[s+i]-c*y)%p
                split(trim(out)); return
    split(h); return roots
def run(i,fn,NB):
    idx=[l.rstrip('\n').split('\t') for l in open('/tmp/agents/S/idx.txt')]
    E=ast.literal_eval(idx[i][4]); m=int(idx[i][1])
    sols=set()
    for l in open(fn):
        t=l.split()
        if t[0]=='S' and int(t[1])==i and int(t[3])<=NB: sols.add((int(t[2]),int(t[3])))
    lams=sorted(set(lam(E,m,c) for c in sols))
    import sympy
    p=(1<<61)-1
    while True:
        p=sympy.nextprime(p+random.randrange(1,10**6))
        ok=all(polymod_roots(list(L),p) for L in lams)
        if ok: break
    tw.PR=p; print('prime',p)
    tests=[]
    for L in lams:
        f=list(L)
        rts=polymod_roots(f,p)
        tests.append((L,rts))
        print('lambda deg',len(L)-1,'roots mod p:',len(rts))
    data=[]
    for L,rts in tests:
        for r0 in rts[:2]:
            R=tw.Rep(r0); M=tw.Mmat(R,E)
            # kernel vector of M: (M01, -M00) or (M11,-M10)
            k=(M[1],(-M[0])%p) if (M[0]%p or M[1]%p) else (M[3],(-M[2])%p)
            data.append((L,R,k))
    a,b,c_,d=E; cnt=0; res={}
    for N in range(0,NB+1):
        for e in ([1] if N==0 else range(-3*N,3*N+1)):
            if gcd(e,N)!=1: continue
            P_=(a-1)*e+b*N; Q_=c_*e+(d-1)*N
            if P_%m or Q_%m or gcd(P_,Q_)!=m: continue
            cnt+=1
            g,x,y=egcd(e,N); G=(e,-y,N,x)
            flags=[]
            for L,R,k in data:
                V=R.rho(G); v=(V[0],V[2])
                flags.append((v[0]*k[1]-v[1]*k[0])%p==0)
            # aggregate per lambda: all roots
            fl=tuple(all(f for (L2,_,_),f in zip(data,flags) if L2==L) for L in lams)
            key=(fl,(e,N) in sols); res[key]=res.get(key,0)+1
    print(i,'cands',cnt,'nsols',len(sols),res)
if __name__=='__main__':
    run(int(sys.argv[1]),sys.argv[2],int(sys.argv[3]))
