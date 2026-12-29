from plib import *
import sympy as sp
A,C=sp.symbols('a c')
mons=[(i,j) for i in range(-3,5) for j in range(-3,5) if -3<=i+j<=4]
for (p,q) in [(1,1),(2,2),(3,3),(1,0),(2,1),(3,2),(3,1)]:
  rows=[];rhs=[]
  for a in range(1,40):
    for c in range(1,40):
      if gcd(a,c)!=1: continue
      rows.append([sp.Rational(a)**i*sp.Rational(c)**j for i,j in mons]); v=a**p*c**(q-p)*S22(c,a)+c**p*a**(q-p)*S22(a,c); rhs.append(sp.Rational(v.numerator,v.denominator))
  M=sp.Matrix(rows); b=sp.Matrix(rhs)
  try:
    sol,params=M.gauss_jordan_solve(b)
    sol=sol.subs({t:0 for t in params})
    print(p,q,sp.factor(sum(s*A**i*C**j for s,(i,j) in zip(sol,mons))))
  except ValueError: print(p,q,'no')
