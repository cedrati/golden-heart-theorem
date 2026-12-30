from pulib import *
def Ts(s): return (1,s,0,1)
def mulF(A,B): return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
def G2of(G1,s):
    P=mulF(mulF(Ts(-s),inv(G1)),Ts(s))
    if not all(Fr(x).denominator==1 for x in P): return None
    return tuple(int(x) for x in P)
def seq(g,G1,J):
    """d2(G1^j g G2^j), j<J ; G2 = T^-s G1^-1 T^s"""
    r=rofg(g); s=Fr(r,m); G2=G2of(G1,s); assert G2 is not None
    out=[]; gj=g; neg=[False]
    for j in range(J):
        out.append(d2g(gj,r)); neg[0]|=gj[2]<=0; gj=mul(mul(G1,gj),G2)
    return out,G2,neg[0]
def analyse(vals,G1):
    """vals[0..7] ; retourne (alpha, exp_nul) : d2(j)-d2(0)= alpha j + partie exponentielle"""
    tr=G1[0]+G1[3]; mu=tr*tr-2
    P=lambda v:[v[i+2]-mu*v[i+1]+v[i] for i in range(len(v)-2)]
    h=P(P(vals)); alpha=Fr(h[1]-h[0],(2-mu)**2)
    D=lambda v:[v[i+1]-v[i] for i in range(len(v)-1)]
    k=D(D(vals))
    return alpha, all(x==0 for x in k[:4])
