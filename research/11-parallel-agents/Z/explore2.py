import os,sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..','C'))
from lib import *
from sympy import symbols, simplify, factor, cancel, Matrix, eye
u=symbols('u')
def sp(x): return sum(c*u**(i+x.s) for i,c in enumerate(x.coeffs())) if not x.iszero() else 0
def SM(R): return Matrix([[sp(R[0][0]),sp(R[0][1])],[sp(R[1][0]),sp(R[1][1])]])
def gsign(e,N):
    g=gmat(e,N); return g
w=(2,2,5,5,5); m=28; E=Eof(w); Ms=SM(Mof(E))
for (a,b) in [(5,2)]:
    D0,cp=Dc(E,m,Mof(E),a,b)
    G0=SM(rho(gmat(a,b))); G0p=SM(rho(gmat(*cp)))
    N=(G0p.inv()*Ms*G0).applyfunc(cancel)
    print('N10',N[1,0]); lam,nu,mu=N[0,0],N[0,1],N[1,1]
    d=u-1/u
    print('Lambda',factor(cancel(lam-mu-nu*d)))
    print('lam',factor(lam)); print('mu',factor(mu)); print('nu',factor(nu))
