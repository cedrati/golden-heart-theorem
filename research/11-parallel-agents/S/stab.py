import sys,ast,random,time
exec(open('/tmp/agents/S/fib.py').read().split("def run(")[0])
exec("\n".join(open("/tmp/agents/S/halfx.py").read().split("\nif __name__")[0].split("\n")[1:]))
import sympy
def setup(E,lam_):
    p=(1<<61)-1; random.seed(1)
    while True:
        p=sympy.nextprime(p+random.randrange(1,10**6))
        r=polymod_roots(list(lam_),p)
        if len(r)>=2: break
    tw.PR=p
    out=[]
    for r0 in r[:2]:
        R=tw.Rep(r0); M=tw.Mmat(R,E)
        k=(M[1],(-M[0])%p) if (M[0]%p or M[1]%p) else (M[3],(-M[2])%p)
        out.append((R,k))
    return p,out
def instab(g,data,p):
    for R,k in data:
        A=R.rho(g); v0=(A[0]*k[0]+A[1]*k[1])%p; v1=(A[2]*k[0]+A[3]*k[1])%p
        if (v0*k[1]-v1*k[0])%p: return False
    return True
def enum(B):
    from math import gcd
    for a in range(-B,B+1):
        for c in range(0,B+1):
            if gcd(a,c)!=1: continue
            if c==0:
                if a not in (1,): continue
                for b in range(-B,B+1): yield (1,b,0,1)
                continue
            # b,d with a d - b c = 1 : d ≡ a^{-1} mod c
            d0=pow(a%c,-1,c) if c>1 else 0
            for d in range(d0-((d0+B)//c)*c, B+1, c):
                if abs(d)>B: continue
                if (a*d-1)%c: continue
                b=(a*d-1)//c
                if abs(b)<=B: yield (a,b,c,d)
if __name__=='__main__':
    idx=[l.rstrip('\n').split('\t') for l in open('/tmp/agents/S/idx.txt')]
    i=int(sys.argv[1]); B=int(sys.argv[2])
    E=ast.literal_eval(idx[i][4])
    c,hs=halves_of(E)
    print(i,idx[i][2],idx[i][3],'nhalves',len(hs),flush=True)
    for h,e in hs:
        p,data=setup(E,h)
        t=time.time(); found=[]; n=0
        for g in enum(B):
            n+=1
            if instab(g,data,p): found.append(g)
        tr=lambda g:abs(g[0]+g[3])
        print(' half deg',len(h)-1,'tested',n,'found',len(found),'non-identity:',[(g,'tr=%d'%(g[0]+g[3])) for g in found if g!=(1,0,0,1)][:15],'%.0fs'%(time.time()-t),flush=True)
