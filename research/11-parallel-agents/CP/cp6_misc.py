"""(1) equivariance Z_{Phi o g} = g^-1 Z_Phi g (g in SL2(Z)) et M_Phi = {Zv in mZ^2} = mZ+Z ;
(2) I(x) = sum_j (6r^2-6rn+n^2)(6s^2-6sn+n^2) = 36 n^4 S22(x,n) (Fractions) ; (3) E est-il une unite fondamentale ?"""
import random
from fractions import Fraction as Fr
from cplib import *
import cypari2; pari=cypari2.Pari()
random.seed(3)
m=28; t=-m*m-2
def Z(P): a,B,C=P; return ((t-B)//2,-C,a,(t+B)//2)
def comp(P,g):  # P o g
    a,B,C=P; p,q,r,s=g
    f=lambda x,y: a*x*x+B*x*y+C*y*y
    A_=f(p,r); C_=f(q,s); return (A_, f(p+q,r+s)-A_-C_, C_)
def mm(X,Y): return (X[0]*Y[0]+X[1]*Y[2],X[0]*Y[1]+X[1]*Y[3],X[2]*Y[0]+X[3]*Y[2],X[2]*Y[1]+X[3]*Y[3])
bad=0; k=0
for n in range(3,3000,2):
    if gcd(n,m)!=1: continue
    for Y in range(n):
        if (m*Y*Y-t*Y+m)%n: continue
        P=phiT(m,t,n,Y); k+=1
        z=Z(P)
        # M_Phi
        for (x,y) in [(1,0),(0,1),(m,0),(m,5),(3,1)]:
            v=mv(z,(x,y)); bad+= ((v[0]%m==0 and v[1]%m==0) != (x%m==0))
        for _ in range(3):
            p,r=random.randint(-50,50),random.randint(-50,50)
            if gcd(p,r)!=1: continue
            _,q0,s0=egcd(p,r); g=(p,-s0,r,q0) # det = p*q0+r*s0 = 1
            assert g[0]*g[3]-g[1]*g[2]==1
            gi=(g[3],-g[1],-g[2],g[0])
            bad+= Z(comp(P,g))!=mm(mm(gi,z),g)
print('(1) formes testees',k,'echecs',bad)
def B2(x): x=x-(x.numerator//x.denominator); return x*x-x+Fr(1,6)
bad=0
for n in range(2,60):
    for x in range(1,n):
        if gcd(x,n)!=1: continue
        S=sum(B2(Fr(j,n))*B2(Fr(x*j,n)) for j in range(n))
        I=sum((6*j*j-6*j*n+n*n)*(6*((x*j)%n)**2-6*((x*j)%n)*n+n*n) for j in range(n))
        bad+= 36*n**4*S!=I
print('(2) echecs',bad)
for w in [(1,9,11,2,2),(1,2,2,11,9),(2,2,5,5,5),(1,1,1,2,1,2,1,2,6)]:
    E,A,mm_,t_=data(w); g=content(qE(E)); Dp=(m**4+4)//g**2
    e=pari.quadunit(Dp); nrm=int(pari.norm(e))
    lam=pari('(-%d+sqrt(%d))/2'%(m*m,m**4+4))
    # lambda = e^k ?  compare logs
    import math
    k_=float(pari.log(abs(lam)))/float(pari.log(abs(e)))
    print(w,'g=',g,'Dp=',Dp,'N(eps)=',nrm,'log|lambda|/log|eps| = %.6f'%k_)
