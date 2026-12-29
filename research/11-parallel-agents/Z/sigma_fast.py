# Version rapide (Laurent exacts, flint) de sigma_check.py :
# d2(P^k c) = d2(c) + d2(c0) k^2 a2b2 + k*sigma, sigma = a2b2 (d2(c0)+d3(c0)) + (a1b2+a2b1) d2(c0)
# a2=det(f0,f), b2=det(f0',f'), a1=det(f,g0e2), b1=det(f',g0'e2) avec les vecteurs normalises (N>0) ; a2b2=+-t^2
# D(P^k c, P'^k c') = det(M G0 T_k G0^-1 v_c, G0' T_k G0'^-1 v_c'), memes mots que D_c ; d_j = coeff de (u-1)^j.
import os,sys,random,math
from fractions import Fraction
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..','C'))
from lib import *
def gbin(s,j):
    r=Fraction(1)
    for i in range(j): r*=Fraction(s-i,i+1)
    return r
def tay(Lp,n=4):
    # u^s p(u) = sum_i c_i u^(i+s); coefficient of x^j with u=1+x : sum_i c_i binom(i+s,j)
    if Lp.iszero(): return [0]*n
    c=Lp.coeffs(); return [sum(ci*gbin(i+Lp.s,j) for i,ci in enumerate(c)) for j in range(n)]
def adj(G): return [[G[1][1],-G[0][1]],[-G[1][0],G[0][0]]]
def det(a,b): return a[0]*b[1]-a[1]*b[0]
random.seed(3); tot=ok=0
for w,m in (((1,9,11,2,2),28),((2,2,5,5,5),28),((1,3,8,3,6),27)):
    E=Eof(w); M=Mof(E)
    A=[(e,N) for N in range(1,30) for e in range(-30,30) if math.gcd(e,N)==1 and cprime(E,m,e,N)]
    for tr in range(8):
        c0=random.choice(A); c=random.choice(A)
        if c==c0: continue
        D0,c0p=Dc(E,m,M,*c0); Dcv,cp=Dc(E,m,M,*c)
        g0=gmat(*c0); g0p=gmat(*c0p)
        t=det(c,c0); s=det(c,(g0[1],g0[3])); spr=det(cp,(g0p[1],g0p[3]))
        T0=tay(D0); d20,d30=T0[2],T0[3]; d2c=tay(Dcv)[2]
        a2=det(c0,c); b2=det(c0p,cp); a1=s; b1=spr
        sigma=a2*b2*(d20+d30)+(a1*b2+a2*b1)*d20; tt=a2*b2
        G0=rho(g0); G0p=rho(g0p); res=[]
        for k in (1,2,-1,3):
            P=mm(mm(G0,T(k)),adj(G0)); Pp=mm(mm(G0p,T(k)),adj(G0p))
            Dk=det2(mv(M,mv(P,vc(*c))),mv(Pp,vc(*cp)))
            Tk=tay(Dk); res.append(Tk[0]==0 and Tk[1]==0 and Tk[2]==d2c+d20*k*k*tt+k*sigma)
        tot+=1; ok+=all(res)
        print(w,'c0',c0,'d2(c0)',d20,'d3(c0)',d30,'c',c,'t',t,'loi k=1,2,-1,3',res,flush=True)
print('TOTAL',ok,'/',tot)
