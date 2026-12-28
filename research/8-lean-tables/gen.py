import sympy as sp
from fractions import Fraction as Fr
from math import gcd
u=sp.symbols('u'); d=u-1/u
def mul(A,B): return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
S=(0,-1,1,0); T=(1,1,0,1); Ti=(1,-1,0,1); Si=(0,1,-1,0); W=(0,1,1,0)
def gam(a,s): a%=s; dd=pow(a,-1,s); return (a,(a*dd-1)//s,s,dd)
def g(e,N): dd=pow(e%N,-1,N); return (e,(e*dd-1)//N,N,dd)
def inv(M): return (M[3],-M[1],-M[2],M[0])
def word(M):
    """M = product of T^q and S (positive powers only)"""
    out=[]; M=tuple(M)
    while M[2]!=0:
        a,c=M[0],M[2]; q=round(Fr(a,c)); 
        if q: out.append(('T',q))
        out.append(('S',1)); A=(a-q*c,M[1]-q*M[3]); M=(M[2],M[3],-A[0],-A[1])
    e=M[0]
    if e==-1: out+= [('S',1),('S',1)]
    n=M[1]*e
    if n: out.append(('T',n))
    P=(1,0,0,1)
    for l,k in out: P=mul(P,S if l=='S' else (1,k,0,1))
    return out,P
def lean(w): return " * ".join("wS" if l=='S' else "wT ^ (%d : ℤ)"%k for l,k in w) or "1"
def rho(w):
    P=sp.eye(2)
    for l,k in w:
        P=(P*(sp.Matrix([[0,-1],[1,0]]) if l=='S' else sp.Matrix([[u**k,sum(u**(k-1-2*i) for i in range(k)) if k>=0 else -sum(u**(-k-1-2*i) for i in range(-k))],[0,u**-k]]))).applyfunc(sp.expand)
    return P
def lp(e):
    """Laurent polynomial -> Lean"""
    e=sp.expand(e)
    if e==0: return '0'
    P=sp.Poly(sp.expand(e*u**60),u); t=[]
    for (k,),c in P.terms():
        k-=60; v="(u : K)" if k==1 else "(u : K) ^ %d"%k if k>1 else "" if k==0 else "(u : K)⁻¹" if k==-1 else "(u : K)⁻¹ ^ %d"%-k
        c=int(c); t.append(("- " if c<0 else "+ ")+(v if abs(c)==1 and v else str(abs(c))+(" * "+v if v else "")))
    s=" ".join(t); return s[2:] if s.startswith("+ ") else "-"+s[2:] if s else "0"
H=[('h23',445,57,54,(7,15)),('h12',395,58,54,(13,20)),('h67',19,11,4,(3,7)),('h34',155,32,24,(11,24)),('h89',151,31,22,(7,27)),('h89b',151,112,103,(7,27)),('h59',4045,718,709,(28,45))]
def data(nm,s,a,b,c):
    g1=mul(mul(gam(a,s),Ti),Si); g2=gam(b,s); w1,P1=word(g1); w2,P2=word(g2); assert P1==g1 and P2==g2
    X=(rho(w1)*sp.Matrix([[d,1],[1,-d]])-rho(w2)).applyfunc(sp.expand); M=X.subs(u,1); m,t=int(M[0,0]),int(M[0,1])
    assert X[1,0]==0 and sp.expand(X[0,0]-X[1,1]-d*X[0,1])==0
    f=Fr(*c)+Fr(t,m); assert f.denominator==c[1]
    h,h2=g(*c),g(f.numerator,c[1]); p=mul(mul(h,T),inv(h)); q=mul(mul(h2,T),inv(h2))
    wp,Pp=word(p); wq,Pq=word(q); assert Pp==p and Pq==q
    assert (X*rho(wp)-rho(wq)*X).applyfunc(sp.expand)==sp.zeros(2,2)
    return dict(nm=nm,s=s,a=a,b=b,m=m,t=t,c=Fr(*c),f=f,w1=w1,w2=w2,wp=wp,wq=wq,X=X)
if __name__=='__main__':
    for h in H:
        D=data(*h); print(D['nm'],D['m'],D['t'],D['c'],'->',D['f']); print('  g1',lean(D['w1'])); print('  g2',lean(D['w2'])); print('  P ',lean(D['wp'])); print('  P\'',lean(D['wq'])); print('  X00',lp(D['X'][0,0])[:200]); print('  X01',lp(D['X'][0,1])[:150])
