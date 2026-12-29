"""Cherche une identite generale rho(g^T) = X rho(g)^T X^-1 (g dans SL2(Z))."""
import random
from common import *
from lib import rho, mm, L, ONE, ZERO, K0
def tr(A): return [[A[0][0], A[1][0]], [A[0][1], A[1][1]]]
def eq(A, B): return all((A[i][j]-B[i][j]).iszero() for i in (0,1) for j in (0,1))
Xs = {'I': [[ONE,ZERO],[ZERO,ONE]], 'R': [[ONE,ZERO],[ZERO,-ONE]], 'W': [[ZERO,ONE],[ONE,ZERO]], 'J': [[ZERO,ONE],[-ONE,ZERO]]}
def inv2(X):  # X has det +-1 with constant entries
    d = X[0][0]*X[1][1]-X[0][1]*X[1][0]
    a = [[X[1][1], -X[0][1]], [-X[1][0], X[0][0]]]
    dc = d.coeffs()[0]
    return [[x if dc == 1 else -x for x in r] for r in a]
random.seed(0)
gs = []
while len(gs) < 30:
    a, b = random.randint(-30, 30), random.randint(-30, 30)
    if math.gcd(a, b) != 1: continue
    import math as mm_
    from lib import gmat
    c = norm(a, b)
    if c[1] == 0: continue
    gs.append(gmat(*c))
for name, X in Xs.items():
    ok = sum(eq(rho((g[0], g[2], g[1], g[3])), mm(mm(X, tr(rho(g))), inv2(X))) for g in gs)
    okn = sum(eq(rho((g[0], g[2], g[1], g[3])), [[-x for x in r] for r in mm(mm(X, tr(rho(g))), inv2(X))]) for g in gs)
    print(name, ok, okn, '/', len(gs))
print('K0 sym:', K0)
