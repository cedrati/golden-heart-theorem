import sys, random
from fractions import Fraction as F
from math import gcd
PR=(1<<61)-1
def inv(a): return pow(a,PR-2,PR)
def mm(A,B):
    return ((A[0]*B[0]+A[1]*B[2])%PR,(A[0]*B[1]+A[1]*B[3])%PR,(A[2]*B[0]+A[3]*B[2])%PR,(A[2]*B[1]+A[3]*B[3])%PR)
class Rep:
    def __init__(s,u):
        s.u=u; s.ui=inv(u); s.d=(u-s.ui)%PR
        s.S=(0,PR-1,1,0); s.Si=(0,1,PR-1,0)
        s.K0=(s.d,1,1,(-s.d)%PR)
    def Tp(s,k):
        X=pow(s.u,k%(PR-1),PR); Y=pow(s.ui,k%(PR-1),PR)
        br=(X-Y)*inv(s.d)%PR
        return (X,br,0,Y)   # rho(T)^k = (u^k, [k], 0, u^-k)
    def rho(s,g):
        # decompose g = T^q1 S T^q2 S ... ; use g = product; reduce: while c!=0: g = T^q S g'
        a,b,c,d=g; R=(1,0,0,1)
        while c!=0:
            q=a//c
            # g = T^q * g1, g1=(a-qc, b-qd, c, d); g1 = S * g2 with g2 = S^-1 g1 = (c,d,-(a-qc),-(b-qd))
            R=mm(R,mm(s.Tp(q),s.S))
            a,b,c,d=c,d,-(a-q*c),-(b-q*d)
        if a==-1: R=tuple((-x)%PR for x in R); a,b,c,d=1,-b,0,1
        assert a==1 and d==1 and c==0
        return mm(R,s.Tp(b))
def imul(A,B): return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
W=(0,1,1,0)
def Mmat(r,E):
    h=imul(E,W)
    M=mm(r.rho(h),r.K0); return ((M[0]-1)%PR,M[1],M[2],(M[3]-1)%PR)
def prop(A,B):
    # A = lam*B ?
    idx=[i for i in range(4) if B[i]%PR]
    if not idx: return all(a%PR==0 for a in A)
    i=idx[0]; lam=A[i]*inv(B[i])%PR
    return all((A[j]-lam*B[j])%PR==0 for j in range(4))
reps=[Rep(123456789123456789%PR),Rep(987654321987654321%PR)]
def twisted_group(E,m,Bd):
    a,b,c,d=E; Ai=(a-1,b,c,d-1)  # E-I, det m^2
    # (E-I)^{-1} = adj/m^2
    adj=(d-1,-b,-c,a-1)
    Ms=[Mmat(r,E) for r in reps]
    found=[]
    for x in range(-Bd,Bd+1):
      for y in range(-Bd,Bd+1):
        for z in range(-Bd,Bd+1):
          # w from xw - yz =1
          if x==0:
            if y*z!=-1: continue
            ws=range(-Bd,Bd+1)
          else:
            if (1+y*z)%x: continue
            ws=[(1+y*z)//x]
          for w in ws:
            if abs(w)>Bd or x*w-y*z!=1: continue
            p=(x,y,z,w)
            q=imul(imul(Ai,p),adj)
            if any(t%(m*m) for t in q): continue
            q=tuple(t//(m*m) for t in q)
            ok=True
            for r,M in zip(reps,Ms):
                if not prop(mm(M,r.rho(p)),mm(r.rho(q),M)): ok=False;break
            if ok: found.append((p,q))
    return found
if __name__=='__main__':
    import ast
    idx=[l.rstrip('\n').split('\t') for l in open('idx.txt')]
    Bd=int(sys.argv[1])
    for i in sys.argv[2:]:
        i=int(i); _,m,w,st,E=idx[i]; E=ast.literal_eval(E); m=int(m)
        f=twisted_group(E,m,Bd)
        print(i,m,w,st,len(f),[p for p,q in f if p not in ((1,0,0,1),(-1,0,0,-1))][:30]); sys.stdout.flush()
