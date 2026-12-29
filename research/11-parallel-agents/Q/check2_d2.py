"""d2(c) a partir du developpement d'Ovsienko ; verification exacte sur le pkl."""
import os, pickle, sys
from fractions import Fraction as Fr
import sympy as sp
from qlib import lib, Ser, Ljet, OvsA, OvsB, s3, HERE

E = (-575, -232, -518, -209); m = 28
M = lib.Mof(E)
J = [[Ljet(M[i][j]) for j in (0, 1)] for i in (0, 1)]
print('jets de M (u=e^t), [m0,m1,m2] :')
for i in (0, 1):
    for j in (0, 1): print('  m%d%d' % (i+1, j+1), [str(t) for t in J[i][j].a])

def xjet(x):
    A, B = OvsA(x), OvsB(x)
    return Ser([x, x + 2*A, x/2 + 2*A + 4*B])

def d2_ovs(e, N, a, b):
    x = xjet(Fr(e, N)); xp = xjet(Fr(a, b))
    F = J[0][1] + J[0][0]*x - J[1][1]*xp - J[1][0]*x*xp
    assert F.a[0] == 0 and F.a[1] == 0, F.a
    return N*b*F.a[2]

g, V = pickle.load(open(os.path.join(HERE, '../C/vals_1_9_11_2_2_1000.pkl'), 'rb'))
bad = 0
for d2, e, N, (a, b) in V:
    bad += (d2_ovs(e, N, a, b) != d2)
print('d2 = N N\' [t^2] F  (F=m12+m11 x-m22 x\'-m21 x x\', x=u[c]_{u^2}) :', len(V), 'points pkl, echecs', bad)

# forme close : d2 = 4m(N^2 B(c) - N'^2 B(c')) + reste ; reste symbolique
e, N = sp.symbols('e N')
a = ((E[0]-1)*e + E[1]*N)/m; b = (E[2]*e + (E[3]-1)*N)/m
def symA(x, d): return (x**2 - x + 1 - 1/d**2)/2
def symBpol(x, d): return x**3/6 - x**2/4 + sp.Rational(7, 12)*x - sp.Rational(1, 4) + (1-2*x)/(4*d**2)  # B sans -10 s3
def sj(S): return [sp.Rational(t.numerator, t.denominator) for t in S.a]
Jm = [[sj(J[i][j]) for j in (0, 1)] for i in (0, 1)]
def mul(p, q): return [p[0]*q[0], p[0]*q[1]+p[1]*q[0], p[0]*q[2]+p[1]*q[1]+p[2]*q[0]]
def add(*ps): return [sum(t) for t in zip(*ps)]
def neg(p): return [-t for t in p]
Bs, Bps = sp.symbols('Bc Bcp')  # B complets symboliques
def xj(x, d, Bsym): A = symA(x, d); return [x, x + 2*A, x/2 + 2*A + 4*Bsym]
x = xj(e/N, N, Bs); xp = xj(a/b, b, Bps)
F = add(Jm[0][1], mul(Jm[0][0], x), neg(mul(Jm[1][1], xp)), neg(mul(mul(Jm[1][0], x), xp)))
print('F0, F1 simplifies :', sp.simplify(F[0]), sp.simplify(F[1]))
d2s = sp.expand(sp.simplify(N*b*F[2]))
cB = sp.simplify(sp.diff(d2s, Bs)); cBp = sp.simplify(sp.diff(d2s, Bps))
print('coef de B(c) :', sp.factor(cB), ' coef de B(c\') :', sp.factor(cBp))
rest = sp.factor(sp.simplify(d2s - cB*Bs - cBp*Bps))
print('reste (independant de B) :', rest)
# avec B = Bpol - 10 s3 :
tot = sp.factor(sp.simplify(rest + cB*symBpol(e/N, N) + cBp*symBpol(a/b, b)))
print('d2 = -40m[N^2 s3(e,N) - N\'^2 s3(a,b)] + P, P =', tot)
P = sp.lambdify((e, N), tot)
bad = 0
for d2, ee, NN, (aa, bb) in V[:3000]:
    val = Fr(-40*m)*(NN*NN*s3(ee, NN) - bb*bb*s3(aa, bb)) + sp.Rational(tot.subs({e: ee, N: NN}))
    sg = 1 if (E[2]*ee + (E[3]-1)*NN) > 0 else -1   # signe de N' brut (pkl normalise N'>0)
    bad += (sg*val != d2)
print('forme close s3 (d2_brut = -40m[N^2 s3(c) - N\'^2 s3(c\')] + P ; d2_pkl = sgn(N\'_brut) d2_brut) : 3000 points, echecs', bad)
