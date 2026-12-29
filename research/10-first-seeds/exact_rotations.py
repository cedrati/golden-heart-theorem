"""Exact checks on the open class (1,9,11,2,2) of a-b = 28, with sympy (independent of the modular searches).
1. The half P of degree 13: discriminant, irreducibility modulo 23, factorisation modulo 7.
2. For each of the five rotations, the starting point infinity forces c = (E00-1)/E10; the cross determinant
   M00 rho(g_c)10 - M10 rho(g_c)00 is a non-zero Laurent polynomial, so this representative gives no coincidence.
These facts were also found independently by ChatGPT (29 December 2026)."""
import os as _os, sys
RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
exec(open(_os.path.join(RES,'10-first-seeds','ideal.py')).read().split("\nif __name__")[0])
import sympy as sp
u,q=sp.symbols('u q')
P=sp.Poly([1,1,2,2,2,3,2,3,3,3,2,2,1,1][::-1],q)
print('P =',P.as_expr()); print('P(1) =',P.eval(1))
print('disc(P) =',sp.factorint(sp.discriminant(P.as_expr(),q)))
print('irreducible mod 23:',sp.Poly(P.as_expr(),q,modulus=23).is_irreducible)
print('P mod 7 =',sp.factor_list(P.as_expr(),modulus=7))
def L(d): return sum(v*u**k for k,v in d.items())
w=(1,9,11,2,2)
for r in range(5):
    E=Eof(w[r:]+w[:r]); M=Mq(E); a,c=E[0]-1,E[2]; g_=sp.gcd(a,c); a//=g_; c//=g_
    if c<0: a,c=-a,-c
    y=pow(a%c,-1,c); g=(a,(a*y-1)//c,c,y); R=Q.rho(g)
    D=sp.factor(sp.expand(L(M[0][0])*L(R[1][0])-L(M[1][0])*L(R[0][0])))
    print('rotation',r,'c =',sp.Rational(a,c),'cross determinant zero:',D==0)
    print('   ',D)
