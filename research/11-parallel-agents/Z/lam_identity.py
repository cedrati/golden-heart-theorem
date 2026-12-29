# Verifie : (1) delta*Lambda = D_c0(u) - (1+delta^2) D_c0(1/u), N=G0'^-1 M G0, Lambda=n11-n22-delta*n12, n21=-D_c0
# (2) formule exacte D_k = D_c + u^-k[k] Lambda a2 b2 + D_c0[u^k[k](a1b2+a2b1)+[k]^2 a2b2+(u^2k-1)a1b1]
import os,sys,random
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..','C'))
from lib import *
from sympy import symbols, cancel, Matrix, expand
u=symbols('u')
def sp(x): return sum(c*u**(i+x.s) for i,c in enumerate(x.coeffs())) if not x.iszero() else 0
def SM(R): return Matrix([[sp(R[0][0]),sp(R[0][1])],[sp(R[1][0]),sp(R[1][1])]])
def SV(v): return Matrix([sp(v[0]),sp(v[1])])
d=u-1/u
def det(a,b): return a[0]*b[1]-a[1]*b[0]
def adms(E,m,H):
    out=[]
    for N in range(1,H):
        for e in range(-H,H):
            if math.gcd(e,N)==1 and cprime(E,m,e,N): out.append((e,N))
    return out
import math
random.seed(1)
for w,m in (((2,2,5,5,5),28),((1,9,11,2,2),28)):
    E=Eof(w); M=Mof(E); Ms=SM(M); A=adms(E,m,40)
    for trial in range(3):
        c0=random.choice(A); D0,c0p=Dc(E,m,M,*c0); D0s=sp(D0)
        G0=SM(rho(gmat(*c0))); G0p=SM(rho(gmat(*c0p)))
        Nm=(G0p.inv()*Ms*G0).applyfunc(cancel)
        Lam=cancel(Nm[0,0]-Nm[1,1]-d*Nm[0,1])
        ok1=cancel(d*Lam-(D0s-(1+d**2)*D0s.subs(u,1/u)))==0
        ok21=cancel(Nm[1,0]+D0s)==0
        # formule D_k
        c=random.choice(A); Dcv,cp=Dc(E,m,M,*c)
        vcv=SV(vc(*c)); vcp=SV(vc(*cp))
        a=G0.inv()*vcv; b=G0p.inv()*vcp
        okk=[]
        for k in (1,2,-1):
            Tk=SM(T(k)); P=G0*Tk*G0.inv(); Pp=G0p*Tk*G0p.inv()
            Dk=det(Ms*P*vcv,Pp*vcp)
            qk=sp(qint(k))
            pred=sp(Dcv)+u**(-k)*qk*Lam*a[1]*b[1]+D0s*(u**k*qk*(a[0]*b[1]+a[1]*b[0])+qk**2*a[1]*b[1]+(u**(2*k)-1)*a[0]*b[0])
            okk.append(cancel(Dk-pred)==0)
        print(w,'c0',c0,'D0==0',D0.iszero(),'identite Lambda',ok1,'n21=-D0',ok21,'c',c,'formule Dk',okk)
