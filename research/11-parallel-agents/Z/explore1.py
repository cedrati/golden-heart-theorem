import os,sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..','C'))
from lib import *
from sympy import symbols, simplify, factor, cancel
u=symbols('u')
def sp(x): return sum(c*u**(i+x.s) for i,c in enumerate(x.coeffs())) if not x.iszero() else 0
w=(2,2,5,5,5); m=28; E=Eof(w); M=Mof(E); print('E',E)
a,b=5,2
D0,cp=Dc(E,m,M,a,b); print('D_c0',D0,'c0p',cp)
v0=vc(a,b); v0p=vc(*cp)
Mv=mv(M,v0)
lam=cancel(sp(Mv[0])/sp(v0p[0])); print('lambda',factor(lam), 'check', simplify(sp(Mv[1])-lam*sp(v0p[1])))
dM=sp(M[0][0]*M[1][1]-M[0][1]*M[1][0]); print('detM',factor(dM)); print('lam^2/detM',factor(cancel(lam**2/dM)))
