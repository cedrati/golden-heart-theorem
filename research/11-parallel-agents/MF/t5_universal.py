"""T5 : forme 'universelle' pour toutes les classes m = 28 de type de Smith (2,392) :
d2 = 28[Psi(z,14Y) - Psi(14z,Y)] + Q_cl(z,Y) + reste ?  avec V f = (14z, Y), A = U diag(2,392) V.
On ajuste Q_cl (forme quadratique) sur des points et on teste le reste (exact)."""
import sys, random
from fractions import Fraction as Fr
from math import gcd
sys.path.insert(0, '../B')
from mflib import setup, admissible, d2, app
from wlib import Psi_cf
from wlib import mm
def smith2(Am):
    """A = U diag(2,392) V, U,V dans SL2(Z) : on cherche v primitif avec (A/2) v = 0 mod 196"""
    a, b, c, d = Am[0][0]//2, Am[0][1]//2, Am[1][0]//2, Am[1][1]//2
    for v in [(x, 1) for x in range(196)] + [(1, x) for x in range(196)]:
        if (a*v[0]+b*v[1]) % 196 == 0 and (c*v[0]+d*v[1]) % 196 == 0: break
    else: raise ValueError
    # u avec det(u, v) = 1
    def eg(x, y):
        if y == 0: return (x, 1, 0)
        g_, p, q = eg(y, x % y); return (g_, q, p-(x//y)*q)
    g_, p, q = eg(v[0], v[1])   # p v0 + q v1 = 1 ; u = (q, -p) : det(u,v) = q v1 + p v0 = 1
    u = (q, -p)
    Vi = [[u[0], v[0]], [u[1], v[1]]]
    V = [[Vi[1][1], -Vi[0][1]], [-Vi[1][0], Vi[0][0]]]
    AV = mm(Am, Vi)
    U = [[Fr(AV[0][0], 2), Fr(AV[0][1], 392)], [Fr(AV[1][0], 2), Fr(AV[1][1], 392)]]
    assert all(x.denominator == 1 for r in U for x in r)
    return U, (2, 392), V
random.seed(2)
for word in [(1, 9, 11, 2, 2), (1, 2, 2, 11, 9), (2, 2, 5, 5, 5), (1, 1, 1, 2, 1, 2, 1, 2, 6), (1, 4, 8, 3, 5), (1, 5, 3, 8, 4)]:
    cl = setup(word); A = cl['A']
    U, D, V = smith2([[A[0], A[1]], [A[2], A[3]]])
    assert D == (2, 392), D
    Vt = (V[0][0], V[0][1], V[1][0], V[1][1])
    pts = []
    for N in range(1, 70):
        for e in range(-2*N, 2*N):
            f = (e, N)
            if gcd(e, N) == 1 and admissible(cl, f) and app(A, f)[1] != 0:
                y = app(Vt, f); assert y[0] % 14 == 0
                z, Y = y[0]//14, y[1]
                if Y == 0 or z == 0: continue
                H = 28*(Psi_cf(z, 14*Y) - Psi_cf(14*z, Y))
                pts.append((z, Y, d2(cl, f) - H))
    # ajuste r = a z^2 + b zY + c Y^2 sur 3 points, teste les autres
    import itertools
    (z1, Y1, r1), (z2, Y2, r2), (z3, Y3, r3) = pts[:3]
    from sympy import Matrix, Rational
    M = Matrix([[z1*z1, z1*Y1, Y1*Y1], [z2*z2, z2*Y2, Y2*Y2], [z3*z3, z3*Y3, Y3*Y3]])
    sol = M.LUsolve(Matrix([Rational(r1.numerator, r1.denominator), Rational(r2.numerator, r2.denominator), Rational(r3.numerator, r3.denominator)]))
    a, b, c = [Fr(int(x.p), int(x.q)) for x in sol]
    bad = sum(1 for z, Y, r in pts if r != a*z*z + b*z*Y + c*Y*Y)
    disc = b*b - 4*a*c
    print(word, 'E=', cl['E'], 'V=', Vt, '\n   Q_cl = %s z^2 + %s zY + %s Y^2, disc %s ; echecs %d / %d' % (a, b, c, disc, bad, len(pts)))
