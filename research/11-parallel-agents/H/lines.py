"""Traitement exact des droites de couche 1.
Pour un sommet p de la bande (vecteur fp) on prend g0 avec det(g0,fp)=1 ; les voisins de Farey de p sont
les f(j) = g0 + j fp, j entier.  Avec gam = pgcd(A fp) et s = (m/pgcd(m,gam))^2, la parabolique P_p^s
envoie f(j) sur f(j+s), preserve l'ensemble admissible, et d2(f(r+s k))^2 est un polynome de degre <= 6 en k
(Lemme H2 du rapport).  On l'interpole (7 points), on le controle sur 3 points de plus, et on prend ses racines
entieres (factorisation exacte dans Z[k] par python-flint)."""
import sys, os, math
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
for d in ('../G', '../C', '../O'):
    sys.path.insert(0, os.path.join(HERE, d))
from flint import fmpz_poly
from fastd2 import D2
from lib import Eof, Mof, Dc, cprime
from farey import Strip, norm, det, egcd, fdist

def mval(E):
    d = (E[0]-1)*(E[3]-1)-E[1]*E[2]; m = math.isqrt(abs(d)); assert m*m == abs(d); return m

def adm(E, m, e, N):
    p = (E[0]-1)*e+E[1]*N; q = E[2]*e+(E[3]-1)*N
    return math.gcd(e, N) == 1 and p % m == 0 and q % m == 0 and math.gcd(p, q) == m

def newton_interp(xs, ys):
    """polynome (coeffs Fraction, degre croissant) passant par les points."""
    n = len(xs); coef = [Fraction(y) for y in ys]
    for j in range(1, n):
        for i in range(n-1, j-1, -1):
            coef[i] = (coef[i]-coef[i-1])/(xs[i]-xs[i-j])
    # convertir en base monomiale
    poly = [Fraction(0)]*n
    for i in range(n-1, -1, -1):
        # poly = poly*(x - xs[i]) + coef[i]
        new = [Fraction(0)]*n
        for d in range(n-1):
            new[d+1] += poly[d]
        for d in range(n):
            new[d] -= xs[i]*poly[d]
        new[0] += coef[i]
        poly = new
    return poly

def evalp(poly, x): return sum(c*x**i for i, c in enumerate(poly))

def int_roots(poly):
    den = 1
    for c in poly: den = den*c.denominator//math.gcd(den, c.denominator)
    P = fmpz_poly([int(c*den) for c in poly])
    if P == 0: return None   # identiquement nul
    out = []
    for fac, mult in P.factor()[1]:
        if fac.degree() == 1:
            a, b = int(fac[1]), int(fac[0])
            if b % a == 0: out.append(-b//a)
    return sorted(out)

class D2safe:
    def __init__(s, E, m):
        s.E = E; s.m = m; s.d = D2(E, m)
    def __call__(s, f):
        e, N = norm(*f)
        if N == 0:   # infini : on passe par E (|d2| invariant par E)
            E = s.E
            e, N = norm(E[0]*e+E[1]*N, E[2]*e+E[3]*N)
        return s.d(e, N)

def line_zeros(E, m, fp, d2, ks=range(-3, 7), check_adm=True):
    """Tous les zeros de d2 parmi les voisins de p (vecteur fp).  Renvoie la liste des
    (j, f(j)) zeros, plus les classes identiquement nulles, plus des stats."""
    a, b = fp
    g_, x, y = egcd(a, b)            # a x + b y = 1
    g0 = (-y, x)                     # det(g0, fp) = -y*b - x*a = -1  -> prendre l'oppose
    g0 = (y, -x); assert det(g0, fp) == 1
    A = (E[0]-1, E[1], E[2], E[3]-1)
    Afp = (A[0]*a+A[1]*b, A[2]*a+A[3]*b)
    gam = math.gcd(*Afp)
    s = (m//math.gcd(m, gam))**2
    f = lambda j: (g0[0]+j*a, g0[1]+j*b)
    zeros = []; full = []; nclass = 0; maxdeg = 0
    for r in range(s):
        if not adm(E, m, *f(r)): continue
        nclass += 1
        if check_adm:
            assert adm(E, m, *f(r+s)) and adm(E, m, *f(r-s))
        K = list(ks)
        vals = [d2(f(r+s*k))**2 for k in K]
        P = newton_interp(K[:7], vals[:7])
        for k, v in zip(K[7:], vals[7:]):
            assert evalp(P, k) == v, ('loi polynomiale violee', fp, r)
        while P and P[-1] == 0: P.pop()
        maxdeg = max(maxdeg, len(P)-1)
        if not P:
            full.append(r); continue
        for k in int_roots(P):
            zeros.append((r+s*k, f(r+s*k)))
    return dict(s=s, nclass=nclass, zeros=zeros, full=full, maxdeg=maxdeg, g0=g0)

def layer01(w, exactD=True):
    """zeros de d2 a distance <= 1 de la bande (une periode de sommets), avec test exact D_c = 0."""
    E = Eof(w); m = mval(E); S = Strip(E); d2 = D2safe(E, m); M = Mof(E) if exactD else None
    res = []
    seen = set()
    for p in S.verts:
        L = line_zeros(E, m, p, d2)
        for j, f in L['zeros']:
            c = norm(*f)
            if c in seen: continue
            seen.add(c)
            dd, info = fdist(S, c)
            soil = None
            if exactD:
                e, N = c
                if N == 0: e, N = norm(E[0]*e+E[1]*N, E[2]*e+E[3]*N)
                D, _ = Dc(E, m, M, e, N); soil = D.iszero()
            res.append(dict(p=p, j=j, c=c, dist=dd, soil=soil, info=info))
        res.append(dict(p=p, line=True, s=L['s'], nclass=L['nclass'], full=L['full'], maxdeg=L['maxdeg'], g0=L['g0']))
    return E, m, S, res

if __name__ == '__main__':
    w = tuple(map(int, sys.argv[1].split(',')))
    E, m, S, res = layer01(w)
    print('E', E, 'm', m, 'sommets/periode', len(S.verts))
    for r in res:
        if r.get('line'):
            print('  ligne p=%s s=%d classes_adm=%d degre_max(d2^2)=%d pleines=%s' % (r['p'], r['s'], r['nclass'], r['maxdeg'], r['full']))
        else:
            print('ZERO', r)
