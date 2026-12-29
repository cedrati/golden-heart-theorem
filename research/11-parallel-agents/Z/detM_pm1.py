# Condition necessaire (sol) : det M = lam*mu, lam=+-u^a F, mu=+-u^b Fbar, et (u^2-1) | (lam-mu) (car Lambda=0).
import os,sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..','C'))
from lib import *
from sympy import symbols, factor_list, Poly, expand, simplify
u=symbols('u')
def sp(x): return sum(c*u**(i+x.s) for i,c in enumerate(x.coeffs())) if not x.iszero() else 0
for w,m in (((1,9,11,2,2),28),((2,2,5,5,5),28),((1,4,8,3,5),28),((1,3,8,3,6),27)):
    E=Eof(w); M=Mof(E); dM=M[0][0]*M[1][1]-M[0][1]*M[1][0]
    c,fs=factor_list(sp(L(dM.p)))
    F,G=fs[0][0],fs[1][0]; d=Poly(F,u).degree()
    Fm=expand(u**d*F.subs(u,1/u))
    print(w,'c',c,'G == mirror(F)?',simplify(Fm-G)==0 or simplify(Fm+G)==0,
          'F(1),G(1)',F.subs(u,1),G.subs(u,1),'F(-1),G(-1)',F.subs(u,-1),G.subs(u,-1),'F(i)',expand(F.subs(u,sp_i)) if False else '')
