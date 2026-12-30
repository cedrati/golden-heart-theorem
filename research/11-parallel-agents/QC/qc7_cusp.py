"""QC7 : formes 'germes' aux pointes.  Pour x0 = z0/Y0 dans X, pi = (1-14 z0 Y0, 14 z0^2; -14 Y0^2, 1+14 z0 Y0) engendre
le stabilisateur de x0 dans Gamma_0^0(14) (+-).  L_x0 := {B : B|pi + r_pi = B} (droite affine B0 + Q l^2, l = Y0 z - z0 Y).
(a) L_x0 non vide sur Q ; denominateurs ; (b) identite H(x0) + B(x0,1) = 0 ? ; (c) pour chaque classe : Delta = Q_cl - B,
d2(x0) = Delta(f0), mu = Delta(f0, g) (g = vecteur avec det(f0,g)=1), invariant mu mod d2 ; aux zeros des classes fertiles :
Delta est-il proportionnel a l^2 (germe = 'sol', symetrie parabolique) ?  (d) les jumelles : mu mod d2 en des points de petit |d2|."""
import sys
from qclib import *
from sympy import Matrix, Rational, symbols
def stab(z0, Y0): return (1 - 14*z0*Y0, 14*z0*z0, -14*Y0*Y0, 1 + 14*z0*Y0)
def germ(z0, Y0):
    p = stab(z0, Y0); r = r_H(p)
    # (B|p - B) = -r : lineaire en B = (A,B,C)
    cols = []
    for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
        q = act(e, p); cols.append([q[i] - e[i] for i in range(3)])
    M = Matrix(3, 3, lambda i, j: cols[j][i])
    rhs = Matrix([-Rational(x.numerator, x.denominator) for x in r])
    sol, params = M.gauss_jordan_solve(rhs)
    sol = sol.subs({t: 0 for t in params})
    return tuple(Fr(int(s.p), int(s.q)) for s in sol)
def bil(Q, v, w):  # forme bilineaire associee : Q(v+w) - Q(v) - Q(w) = 2 bil
    return Fr(ev(Q, (v[0]+w[0], v[1]+w[1])) - ev(Q, v) - ev(Q, w), 2)
def gvec(z0, Y0):
    def eg(a, b):
        if b == 0: return (a, 1, 0)
        g_, x, y = eg(b, a % b); return (g_, y, x-(a//b)*y)
    g_, x, y = eg(z0, Y0)   # z0 x + Y0 y = +-1 ; det(f0, g) = z0 g1 - Y0 g0 = 1 avec g = (-y, x)*sgn
    s = g_
    g = (-y*s, x*s); assert z0*g[1] - Y0*g[0] == 1
    return g
if __name__ == '__main__':
    import random
    rng = random.Random(5)
    # (a)(b)
    xs = [(-41, 9), (17, 15), (1, 3), (5, 3), (-107, 15), (31, 3)] + [(z, Y) for z, Y in ((rng.randint(-300, 300), rng.randint(1, 120)) for _ in range(80)) if inX(z, Y)][:30]
    badb = 0; dens = set()
    for z0, Y0 in xs:
        B = germ(z0, Y0); dens |= {x.denominator for x in B}
        badb += (H(Fr(z0, Y0)) + B[0]*Fr(z0, Y0)**2 + B[1]*Fr(z0, Y0) + B[2]) != 0
    print('(a) %d pointes : L_x0 non vide sur Q, denominateurs de B0 : %s' % (len(xs), sorted(dens)))
    print('(b) H(x0) + B(x0) = 0 : echecs %d / %d' % (badb, len(xs)))
    # (c) zeros des classes fertiles (QC5) et points des jumelles
    zeros = {'cous': [(27, 5), (29, 5)], 'tem': [(-107, 11), (-125, 13), (-965, 99), (-1181, 123)],
             'c1483': [(-11, 5), (-269, 117)], 'c1538': [(39, 5), (269, 33), (1361, 173), (1489, 179), (1587, 193)]}
    for key, L in zeros.items():
        Q = DATA[key][2]
        for z0, Y0 in L:
            B = germ(z0, Y0); D = sub(Q, B); f0 = (z0, Y0); g = gvec(z0, Y0)
            print('(c) %-6s zero %d/%d : Delta(f0) = %s, mu = Delta(f0,g) = %s, Delta(g) = %s -> Delta = lambda l^2 : %s'
                  % (key, z0, Y0, ev(D, f0), bil(D, f0, g), ev(D, g), ev(D, f0) == 0 and bil(D, f0, g) == 0))
    # (d) invariant mu mod d2 sur des points quelconques, toutes classes
    for key in DATA:
        Q = DATA[key][2]; out = []; divis = 0; n = 0
        for z0, Y0 in xs:
            B = germ(z0, Y0); D = sub(Q, B); f0 = (z0, Y0); g = gvec(z0, Y0)
            d = ev(D, f0); mu = bil(D, f0, g)
            assert d == d2_x(Q, z0, Y0)
            n += 1; divis += (d != 0 and (mu / d).denominator == 1)
            if len(out) < 4: out.append('%d/%d: d2=%s mu=%s' % (z0, Y0, d, mu))
        print('(d) %-6s : mu multiple de d2 en %d / %d pointes ; ex. %s' % (key, divis, n, ' ; '.join(out)))
