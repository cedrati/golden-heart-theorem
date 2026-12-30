"""GAP10 : symetries exactes de d2 (jumelles).  Pour gamma dans Gamma' = Gamma_0^0(14) (coord. (z,Y), det 1), MF donne
d2(gamma v) = d2(v) + C~_gamma(v) avec C~_gamma forme quadratique binaire (demontre, MF ; cf. AR5).  Donc :
C~_gamma = 0  <=>  C~_gamma s'annule en 3 points projectivement distincts (preuve ecrite : une forme binaire de degre 2
non nulle a au plus 2 zeros projectifs).  On calcule C~_gamma exactement (3 points admissibles + 5 de controle).
Candidats : blocs w des fractions continues des quasi-zeros (|d2| = 1680), g = M_P M_w M_P^-1, puis g, g^2 s'ils sont dans Gamma'."""
import json, random, sys
from fractions import Fraction as Fr
from gaplib import *
CLS = sys.argv[1] if len(sys.argv) > 1 else 'twins'
I = info(CLS); Q = I['Q']
def M(w):
    g = (1, 0, 0, 1)
    for a in w: g = MF.mul(g, (a, 1, 1, 0))
    return g
def inv(g):
    a, b, c, d = g; D = a*d - b*c; return (d*D, -b*D, -c*D, a*D)
def inG(g): return g[0]*g[3] - g[1]*g[2] == 1 and g[1] % 14 == 0 and g[2] % 14 == 0
def nz(v): return v if v[1] > 0 else (-v[0], -v[1])
RNG = random.Random(7)
TEST = []
while len(TEST) < 8:
    z, Y = RNG.randrange(-900, 900), RNG.randrange(1, 120)
    if admissible_zY(z, Y) and all(z*Y2 != z2*Y for z2, Y2 in TEST): TEST.append((z, Y))
def Ctilde(g):
    """C~_g evaluee en 8 points ; renvoie (forme ajustee sur 3 points, liste des 8 valeurs, forme coherente ?)"""
    vals = []
    for v in TEST:
        u = nz(MF.app(g, v)); vals.append(d2_bhk(Q, *u) - d2_bhk(Q, *v))
    # ajuste a z^2 + b zY + c Y^2 sur les 3 premiers
    import sympy
    A = sympy.Matrix([[z*z, z*Y, Y*Y] for z, Y in TEST[:3]]); bvec = sympy.Matrix([sympy.Rational(x.numerator, x.denominator) for x in vals[:3]])
    sol = A.LUsolve(bvec); f = tuple(Fr(int(s.p), int(s.q)) for s in sol)
    ok = all(f[0]*z*z + f[1]*z*Y + f[2]*Y*Y == v for (z, Y), v in zip(TEST, vals))
    return f, vals, ok
if __name__ == '__main__':
    found = {}
    J = json.load(open('gap2_%s_1000000000.json' % CLS))
    T0 = int(sys.argv[2]) if len(sys.argv) > 2 else 2; LV = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else [1680]
    pts = [(z, Y) for z, Y, n, d in J['pts'] if abs(d) in LV and orbit_t(z, Y) == T0]
    from gap11help import minY
    cand = set()
    for z, Y in pts:
        z, Y = minY(z, Y); f = cf(z, Y)
        for i in range(1, len(f)):
            for L in range(1, 9):
                if i + L > len(f): break
                g = MF.mul(M(f[:i]), MF.mul(M(f[i:i+L]), inv(M(f[:i]))))
                for h in (g, MF.mul(g, g)):
                    if inG(h): cand.add(h); break
    print('%s : %d quasi-zeros, %d candidats gamma dans Gamma\'' % (CLS, len(pts), len(cand)))
    zero = []
    for g in sorted(cand, key=lambda g: abs(g[0] + g[3])):
        f, vals, ok = Ctilde(g)
        assert ok, 'C~ non quadratique ?!'
        if f == (0, 0, 0): zero.append(g)
    print('   dont C~_gamma = 0 (d2 o gamma = d2 partout) : %d' % len(zero))
    for g in zero[:40]: print('     gamma = %s, tr = %d' % (g, g[0] + g[3]))
    json.dump(zero, open('gap10_%s_K.json' % CLS, 'w'))
