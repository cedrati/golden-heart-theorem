"""B (1) : forme symbolique de la reduction de Hecke en coordonnees (z, Y) : y = V f = (14 z, Y).
d2 = 1120 Y^2 [196 s3(z,14Y) - s3(14z,Y)] + R(z,Y)  ; on calcule R et on verifie."""
import os, sys, pickle, random
import sympy as sp
from fractions import Fraction as Fr
from math import gcd
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from hecke import *

z, Y = sp.symbols('z Y')
Vi = sp.Matrix(V).inv(); Um = sp.Matrix(U); Am = sp.Matrix(A); Em = sp.Matrix([[E[0], E[1]], [E[2], E[3]]])
f = Vi*sp.Matrix([14*z, Y]); w = sp.Matrix([z, 14*Y]); fp = Um*w
assert sp.simplify(Am*f/m - fp) == sp.zeros(2, 1)
def dt(a, b): return a[0]*b[1]-a[1]*b[0]
def QXs(X, v): return dt(v, sp.Matrix(X).applyfunc(sp.nsimplify)*v)
Yhm = sp.Matrix(Yh).applyfunc(sp.nsimplify)
Qtot = m*(QXs(ZU, w) + QXs(ZV, f)) + dt(Yhm*(Em*f), fp) + 2*dt(f, fp)
Qtot = sp.expand(Qtot)
N_, Np = f[1], fp[1]
small = m*sp.Rational(U[1][0])/(w[1]*Np) + m*sp.Rational(V[1][0])/(N_*Y) - sp.Rational(E[2])/(N_*Np)
cub = m*(z**3/(3*14*Y) - (14*z)**3/(3*Y))     # partie e^3/(3N) des deux Psi
print('f =', list(f), " f' =", list(fp))
print('Qtot(z,Y) =', sp.factor(Qtot))
print('cubic part =', sp.simplify(cub))
print('small =', sp.factor(sp.together(small)))
R = sp.together(Qtot + cub + small)
print('R(z,Y) =', sp.factor(R))

def s3(h, k):
    # s3(h,k) = sum_{j=1}^{k-1} (j/k) B3bar(h j / k)
    tot = Fr(0)
    for j in range(1, k):
        x = Fr((h*j) % k, k)
        tot += Fr(j, k)*(x**3 - Fr(3, 2)*x**2 + Fr(1, 2)*x)
    return tot

if __name__ == '__main__':
    # verification avec la formule finale ecrite en dur (la version lambdify precedente etait boguee)
    g, Vals = pickle.load(open(os.path.join(HERE, '..', 'C', 'vals_1_9_11_2_2_1000.pkl'), 'rb'))
    random.seed(1); bad = 0; S = random.sample(Vals, 300)
    for d, e, N, cp in S:
        y1, YY = mv(V, (e, N)); zz = y1//14
        if YY < 0: zz, YY = -zz, -YY     # Psi pair : on normalise Y>0
        val = 1120*YY**2*(196*s3(zz % (14*YY), 14*YY) - s3((14*zz) % YY, YY)) \
              - 10*Fr(165186*YY**3 + 123355*YY**2*zz + 30786*YY*zz**2 + 2561*zz**3, YY)
        if val.denominator != 1 or abs(val) != abs(d): bad += 1
    print('verif 300 points (s3 explicite) : mismatches', bad)
