import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
import sys,pickle,random
sys.path[:0]=[_os.path.join(RES,'2-heart'),_os.path.join(RES,'9-germination'),_os.path.join(RES,'3-lambda'),_os.path.join(RES,'1-slope-and-core')]
import os; os.chdir(_os.path.join(RES,'2-heart'))
from cls import cyc
import check_germ as Q
import sympy as sp
from math import gcd
from collections import Counter,defaultdict
u=sp.symbols('u'); im,iv,W=Q.im,Q.iv,Q.W
P=(1<<61)-1; US=[random.Random(7).randrange(2,P) for _ in range(2)]
def ecls(E): r=cyc(E); return (E[0]+E[3],)+tuple(r)
def qtr(E):
    R=Q.mm(Q.rho(im(E,W)),Q.K0); return Q.pa(R[0][0],R[1][1])
def F(E): # -delta^2 - tr
    return Q.pa({2:-1,-2:-1,0:2},qtr(E),-1)
def norm(f):
    """all? decide f = x(u) x(1/u); returns list of irreducible data or None"""
    if not f: return 'zero'
    lo=min(f); p=sp.Poly({(k-lo,):v for k,v in f.items()},u); c,L=sp.factor_list(p); L=[(q,e) for q,e in L]
    if c<0 or sp.integer_nthroot(int(c),2)[1] is False: return None
    d={}
    for q,e in L:
        if q.as_expr()==u: continue
        d[tuple(q.all_coeffs())]=e
    x=[]
    seen=set()
    for q,e in d.items():
        r=q[::-1]; r=r if r[0]>0 else tuple(-t for t in r)
        if q in seen: continue
        if r==q:
            if e%2: return None
            x.append((q,e//2))
        else:
            if d.get(r)!=e: return None
            seen.add(r); x.append((q,e))
    return x
def rmod(M,v):
    vi=pow(v,P-2,P); di=pow(v-vi,P-2,P); R=(1,0,0,1); 
    mm=lambda A,B:((A[0]*B[0]+A[1]*B[2])%P,(A[0]*B[1]+A[1]*B[3])%P,(A[2]*B[0]+A[3]*B[2])%P,(A[2]*B[1]+A[3]*B[3])%P)
    def T(k): a,b=pow(v,k%(P-1),P),pow(vi,k%(P-1),P); return (a,(a-b)*di%P,0,b)
    while M[2]:
        q=M[0]//M[2]; R=mm(mm(R,T(q)),(0,P-1,1,0)); M=im((0,1,-1,0),im((1,-q,0,1),M))
    if M[0]<0: R=tuple(-x%P for x in R); M=tuple(-x for x in M)
    return mm(R,T(M[1]))
def cusp_search(E,m,NM):
    """cusps c with (E~-1)v_c ~ v_c'. returns first (e,N) and tried count"""
    mats=[]
    for v in US:
        R=rmod(im(E,W),v); d=(v-pow(v,P-2,P))%P
        mats.append(((R[0]*d+R[1]-1)%P,(R[0]-R[1]*d)%P,(R[2]*d+R[3])%P,(R[2]-R[3]*d-1)%P))
    tried=0
    for N in range(0,NM+1):
        for e in ([1] if N==0 else range(-3*N,3*N+1)):
            if gcd(e,N)!=1: continue
            a=(E[0]-1)*e+E[1]*N; b=E[2]*e+(E[3]-1)*N
            if a%m or b%m or gcd(a,b)!=m: continue
            a//=m;b//=m; tried+=1
            if b<0: a,b=-a,-b
            def g(e,N):
                if N==0: return (e,0,0,e)
                if N==1: return (e,-1,1,0)
                y=pow(e%N,-1,N); return (e,(e*y-1)//N,N,y)
            G,H=g(e,N),g(a,b); ok=True
            for v,M in zip(US,mats):
                A,B=rmod(G,v),rmod(H,v); x=(M[0]*A[0]+M[1]*A[2])%P; y=(M[2]*A[0]+M[3]*A[2])%P
                if (x*B[2]-y*B[0])%P: ok=False;break
            if ok: return (e,N),tried
    return None,tried
def classes(m):
    t=m*m; D={}
    for a in range(0,t+1):
        d=t-a; n=a*d+1
        for b in sp.divisors(n):
            E=(-a,-b,-n//b,-d) if False else (-a,-b,-(n//b),-d); k=ecls(E)
            if k not in D or max(map(abs,E))<max(map(abs,D[k])): D[k]=E
    return D
if __name__=='__main__':
    tot=Counter(); M=int(sys.argv[1]); NM=int(sys.argv[2])
    for m in range(1,M+1):
        c=Counter(); ex=defaultdict(list)
        for k,E in sorted(classes(m).items(),key=lambda kv:(len(kv[0][2]),kv[0])):
            f=F(E); n=norm(f); w,tr=cusp_search(E,m,NM); s=(n is not None, w is not None); c[s]+=1; ex[s].append((k[2],w,n if n!='zero' else n))
        print('m',m,{('norme' if a else 'pas norme',('germe' if b else 'rien')):v for (a,b),v in c.items()},flush=True); tot.update(c)
        for z in ex[(True,False)][:4]+ex[(False,True)][:3]: print('   !',z)
    print(tot)
