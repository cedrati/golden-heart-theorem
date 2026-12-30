"""MU1b : partie polynomiale Pi_g(x) de r_g (calcul symbolique sympy) :
r_g(x) = 1120*{196*[s3(a,14c)U^2 - 3/2 t22(d,14c)U + s3(d,14c)] - [s3(a,c/14)U^2 - 3/2 t22(d,c/14)U + s3(d,c/14)]} + Pi_g(x)."""
import sympy as sp
a, b, c, d, x = sp.symbols('a b c d x')
U = c*x + d
cub = lambda t: 2561*t**3 + 30786*t**2 + 123355*t + 165186
ycub = (2561*(a*x+b)**3 + 30786*(a*x+b)**2*U + 123355*(a*x+b)*U**2 + 165186*U**3)/U
c1, c2 = 14*c, c/14
Pi = 1120*(196*(U**3/(120*c1**3) + 1/(120*c1**3*U)) - (U**3/(120*c2**3) + 1/(120*c2**3*U))) - 10*(ycub - cub(x))
Pi = sp.together(sp.expand(Pi.subs(b, (a*d-1)/c)))
Pi = sp.factor(sp.cancel(Pi))
num, den = sp.fraction(Pi)
print('Pi_g(x) =', sp.collect(sp.expand(num), x), ' / ', den)
print('degre en x du numerateur :', sp.degree(sp.expand(num), x))
