"""Piste P : bibliotheque exacte (Fractions). F(g)=phi(g) g e0, cocycle d'ordre 2."""
from fractions import Fraction as Fr
from math import gcd
def mul(A,B): return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
def mv(A,v): return (A[0]*v[0]+A[1]*v[1],A[2]*v[0]+A[3]*v[1])
Sm=(0,-1,1,0); Tm=(1,1,0,1); Ti=(1,-1,0,1); Si=(0,1,-1,0); I=(1,0,0,1)
G2T=(Fr(1,2),Fr(1),Fr(1),Fr(1,2))   # gamma2(T)
def word(g):
    """g = product of letters from left; returns list of 'S','T','t'(T^-1) with g = w1 w2 ... and sign"""
    a,b,c,d=g; w=[]
    while c!=0:
        q=a//c   # g = T^q S (S^-1 T^-q g)
        w+= ['T']*q if q>=0 else ['t']*(-q)
        w.append('S')
        g=mul(Si,mul((1,-q,0,1),g)); a,b,c,d=g
    # g = +-T^k
    s=1 if a==1 else -1
    k=b*a
    w+= ['T']*k if k>=0 else ['t']*(-k)
    return w,s
def F(g):
    """F(g)=phi(g) g e0 via F(Sh)=S F(h), F(Th)=gamma2(T) h e0 + T F(h); F(-h)=-F(h)"""
    w,s=word(g)
    h=I; Fv=(Fr(0),Fr(0))
    for L in reversed(w):
        if L=='S': Fv=mv(Sm,Fv); h=mul(Sm,h)
        elif L=='T':
            he=(h[0],h[2]); l=mv(G2T,he); t=mv(Tm,Fv); Fv=(l[0]+t[0],l[1]+t[1]); h=mul(Tm,h)
        else:  # T^-1 h : F(h)=gamma2 (T^-1h)e0 + T F(T^-1 h)
            h2=mul(Ti,h); he=(h2[0],h2[2]); l=mv(G2T,he)
            Fv=mv(Ti,(Fv[0]-l[0],Fv[1]-l[1])); h=h2
    assert h==tuple(s*t for t in g), (h,g)
    return (s*Fv[0],s*Fv[1])
def B2(x):
    x=x-(x.numerator//x.denominator); return x*x-x+Fr(1,6)
def S22(a,c):
    c=abs(c); return sum(B2(Fr(j,c))*B2(Fr(a*j,c)) for j in range(c))
def Phi1(g):
    a,b,c,d=g
    if c==0: return Fr(b) if a==1 else Fr(b)  # F1(+-T^k)=+-k = b
    return 30*c*abs(c)*S22(a,c)-Fr(5*c,6)+Fr(a*a+d*d,2*c)
def mk(a,c):
    """some g with first column (a,c)"""
    if c==0: return (a,0,0,a)
    g_=gcd(a,c); assert g_==1
    # b,d with ad-bc=1
    d=pow(a%abs(c),-1,abs(c)) if abs(c)>1 else 0
    if abs(c)==1: d=0; b=-1*c  # a*0-b*c=1 -> b=-1/c
    else: b=(a*d-1)//c
    assert a*d-b*c==1
    return (a,b,c,d)
