# Obstruction : si D_c0 == 0 alors N=G0'^-1 M G0 est triangulaire, det M = N11*N22 dans Z[u,1/u], N11(1)=N22(1)=+-m.
# On factorise det M pour les jumelles et quelques classes fertiles.
import os,sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..','C'))
from lib import *
from sympy import symbols, factor_list, Poly
u=symbols('u')
def sp(x): return sum(c*u**(i+x.s) for i,c in enumerate(x.coeffs())) if not x.iszero() else 0
for w,m in (((1,9,11,2,2),28),((2,2,5,5,5),28),((1,4,8,3,5),28),((1,3,8,3,6),27),((1,5,5),6)):
    E=Eof(w); M=Mof(E); dM=M[0][0]*M[1][1]-M[0][1]*M[1][0]
    p=Poly(dM.p.coeffs()[::-1] and sp(L(dM.p))*1,u)
    c,fs=factor_list(p.as_expr())
    print(w,'m',m,'lo',dM.lo(),'deg',dM.p.degree(),'detM(1)',dM.ev(1))
    for f,e in fs: print('   facteur deg',Poly(f,u).degree(),'mult',e,'valeur en 1:',f.subs(u,1))
