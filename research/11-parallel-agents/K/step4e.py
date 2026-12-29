"""c^3 kappa2(Sigma) est pair en a et invariant par a->a^{-1} : on teste les sommes paires de poids 4.
S22(a,c) = sum_j B2bar(j/c) B2bar(aj/c), s(a,c)^2 ; plus polynome en c. Entrainement c<30, test 30<=c<80."""
from step4c import *
def B2(x): x=x-(x.numerator//x.denominator); return x*x-x+F(1,6)
def S22(a,c): return sum(B2(F(j,c))*B2(F(a*j,c)) for j in range(c))
def fe(a,b,c,d):
    s=ded(a,c)
    return [F(c**3)*S22(a,c), F(c**3)*s*s, F(c**3)*s3(a,c)*s, F(c**3),F(c**2),F(c),F(1),F(1,c)]
import step4c; step4c.fe=fe; step4c.nm=['c^3 S22','c^3 s^2','c^3 s3 s','c^3','c^2','c','1','1/c']
if __name__=='__main__':
  for w in ['Sig','J']:
    try: step4c.run(w)
    except ValueError as ex: print(w,'incompatible')
