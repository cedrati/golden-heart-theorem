from plib import *
import sympy as sp
A,C=sp.symbols('a c')
mons=[(i,j) for i in range(-1,4) for j in range(-1,4) if -2<=i+j<=3]
rows=[];rhs=[]
for a in range(1,30):
  for c in range(1,30):
    if gcd(a,c)!=1: continue
    rows.append([sp.Rational(a)**i*sp.Rational(c)**j for i,j in mons]); v=a*a*S22(c,a)+c*c*S22(a,c); rhs.append(sp.Rational(v.numerator,v.denominator))
M=sp.Matrix(rows); b=sp.Matrix(rhs)
sol=M.solve_least_squares(b)
P=sum(s*A**i*C**j for s,(i,j) in zip(sol,mons))
print(sp.factor(P)); print('resid',max(abs(x) for x in (M*sol-b)))
