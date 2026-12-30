import sys, math, random
sys.path.insert(0,'/home/claude/golden-heart-theorem/research/11-parallel-agents/O')
from fastd2 import D2, gmat
p=7
def rm(a,b): return ((a[0]*b[0])%p,(a[0]*b[1]+a[1]*b[0])%p,(a[0]*b[2]+a[1]*b[1]+a[2]*b[0])%p)
def ra(a,b): return tuple((x+y)%p for x,y in zip(a,b))
def rs(a,b): return tuple((x-y)%p for x,y in zip(a,b))
def mmR(A,B): return (ra(rm(A[0],B[0]),rm(A[1],B[2])), ra(rm(A[0],B[1]),rm(A[1],B[3])), ra(rm(A[2],B[0]),rm(A[3],B[2])), ra(rm(A[2],B[1]),rm(A[3],B[3])))
O=(0,0,0); I=(1,0,0); m1=(6,0,0); u=(1,1,0); ui=(1,6,1)
RT=(u,I,O,ui); RS=(O,m1,I,O); RTi=(ui,m1,O,u); RSi=(O,I,m1,O)
def rhobar(g):
    # g integer (a,b,c,d) det 1 ; write g as word: g = T^{q1} S T^{q2} S ... (like wlib.word)
    a0,a1,a2,a3=g; R=(I,O,O,I)
    def Tq(R,q):
        for _ in range(abs(q)): R=mmR(R,RT if q>0 else RTi)
        return R
    while a2:
        q=a0//a2; R=Tq(R,q); R=mmR(R,RS)
        b0,b1=a0-q*a2,a1-q*a3; a0,a1,a2,a3=a2,a3,-b0,-b1
    if a0<0:
        R=mmR(R,mmR(RS,RS)); a0,a1,a2,a3=-a0,-a1,-a2,-a3
    assert a0==1 and a3==1 and a2==0
    return Tq(R,a1)
E=(-575,-232,-518,-209); hm=(E[1],E[0],E[3],E[2])
Rh=rhobar(hm)
K0=(rs(u,ui),I,I,rs(O,rs(u,ui)))
M=mmR(Rh,K0); M=(rs(M[0],I),M[1],M[2],rs(M[3],I))
def D(g,gp):
    Rg=rhobar(g); Rgp=rhobar(gp)
    v=(Rg[0],Rg[2]); w=(Rgp[0],Rgp[2])
    Mv=(ra(rm(M[0],v[0]),rm(M[1],v[1])), ra(rm(M[2],v[0]),rm(M[3],v[1])))
    return rs(rm(Mv[0],w[1]),rm(Mv[1],w[0]))
if __name__=="__main__":
    print("rho(h) mod (7,x^3):",Rh); print("M:",M)
    d2=D2(E,28); A=(E[0]-1,E[1],E[2],E[3]-1)
    cnt=0; bad=0; badf=0; tab={}
    random.seed(1)
    while cnt<3000:
        e=random.randint(-3000,3000); N=random.randint(1,3000)
        if math.gcd(e,N)!=1: continue
        a=A[0]*e+A[1]*N; b=A[2]*e+A[3]*N
        if a%28 or b%28: continue
        a//=28; b//=28
        if math.gcd(a,b)!=1: continue
        g=gmat(e,N); gp=gmat(a,b) if b>0 else (tuple(-x for x in gmat(-a,-b)) if b<0 else None)
        if gp is None: continue
        # random right multiplication by T^k to vary b,d
        k=random.randint(-5,5); g=(g[0],g[1]+k*g[0],g[2],g[3]+k*g[2])
        Dv=D(g,gp); cnt+=1
        if Dv[0] or Dv[1]: bad+=1
        val=d2(e,N)
        n=(a*N-b*e)%7   # det(f',f)
        tab.setdefault(n,set()).add((Dv[2], val%7))
        if (Dv[2]*n-(2-4*n*n))%7: badf+=1
    print(cnt,"nonzero low coeffs",bad,"formula fails",badf)
    print(tab)
