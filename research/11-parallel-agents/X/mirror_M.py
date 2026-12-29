"""Test de l'identite matricielle derriere la relation miroir : rho(S)^-1 M* rho(S) =? +-u^k adj(M)."""
from common import *
from lib import rho, mm, L, ONE, ZERO
def adj(A): return [[A[1][1], -A[0][1]], [-A[1][0], A[0][0]]]
def eq(A, B):
    return all(A[i][j].coeffs() == B[i][j].coeffs() and (A[i][j].iszero() or A[i][j].lo() == B[i][j].lo()) for i in (0,1) for j in (0,1))
def neg(A): return [[-x for x in r] for r in A]
S = (0, -1, 1, 0); Si = (0, 1, -1, 0)
for w in [(1,9,11,2,2), (2,2,5,5,5), (1,1,1,7,9), (1,2,2), (3,), (1,2,1,6,3,2,2)]:
    E = Eof(w); Et = transpose(E); M = Mof(E); Mt = Mof(Et)
    N = mm(mm(rho(Si), Mt), rho(S)); A = adj(M)
    print(w, '+adj' if eq(N, A) else ('-adj' if eq(N, neg(A)) else 'non'))
# toutes les classes du tableau + verifs auxiliaires
from table import CLASSES
from lib import S as RS
print('rho(S) =', RS, ' rho(S)^2 =', mm(RS, RS), ' det rho(S) =', RS[0][0]*RS[1][1]-RS[0][1]*RS[1][0])
for w in CLASSES:
    E = Eof(w); Et = transpose(E); M = Mof(E); Mt = Mof(Et)
    N = mm(mm(rho(Si), Mt), rho(S)); A = adj(M)
    print('table', w, '+adj' if eq(N, A) else ('-adj' if eq(N, neg(A)) else 'non'))
