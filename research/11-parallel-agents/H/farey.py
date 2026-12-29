"""Bande de Farey de l'axe de E, triangles, aretes de bord, et distance de Farey exacte a la bande.
Importe ../G/strip.py (marche exacte dans les triangles) et ../C/lib.py."""
import sys, os, math
from functools import lru_cache
HERE = os.path.dirname(os.path.abspath(__file__))
for d in ('../G', '../C', '../O'):
    sys.path.insert(0, os.path.join(HERE, d))
from lib import Eof
from strip import strip, Fix, mul, inv

def norm(a, b):
    if b < 0 or (b == 0 and a < 0): a, b = -a, -b
    return (a, b)

def act(M, x):
    a, b = M[0]*x[0]+M[1]*x[1], M[2]*x[0]+M[3]*x[1]
    g = math.gcd(a, b); return norm(a//g, b//g)

def det(x, y): return x[0]*y[1]-x[1]*y[0]

class Strip:
    """Une periode de la bande : sommets, triangles (3 sommets), aretes de bord, et leurs E-translates."""
    def __init__(s, E):
        s.E = E; s.Ei = inv(E)
        verts, edges, _ = strip(E)
        s.verts = verts          # sommets d'une periode (au moins)
        s.edges = [tuple(e) for e in edges]   # aretes traversees successives
        s.tris = []; s.bound = []
        for e1, e2 in zip(edges, edges[1:]):
            tri = set(e1) | set(e2)
            assert len(tri) == 3
            s.tris.append(tuple(tri))
            b = tuple(set(e1) ^ set(e2)); assert len(b) == 2
            s.bound.append(b)
        s.F = Fix(E)
        s._cache = {}
    def pw(s, j):
        if j not in s._cache:
            M = (1, 0, 0, 1)
            for _ in range(abs(j)): M = mul(M, s.E if j > 0 else s.Ei)
            s._cache[j] = M
        return s._cache[j]
    def vset(s, J):
        S = set()
        for j in range(-J, J+1):
            for v in s.verts: S.add(act(s.pw(j), v))
        return S
    def bset(s, J):
        B = []
        for j in range(-J, J+1):
            for (p, q) in s.bound: B.append((act(s.pw(j), p), act(s.pw(j), q)))
        return B
    def beyond(s, x, p, q):
        """x strictement dans l'arc coupe par l'arete (p,q), du cote oppose a l'axe."""
        g = (p[0], q[0], p[1], q[1]); dt = det(p, q); assert abs(dt) == 1
        gi = inv(g)
        y = (gi[0]*x[0]+gi[1]*x[1], gi[2]*x[0]+gi[3]*x[1])
        if y[1] == 0 or y[0] == 0: return False   # x = p ou q
        sy = 1 if y[0]*y[1] > 0 else -1
        s.F.t = 1
        sx = s.F.sign_g_inv_minus(g, (0, 1), 1)
        s.F.t = -1
        sx2 = s.F.sign_g_inv_minus(g, (0, 1), -1)
        assert sx == sx2, "les deux points fixes doivent etre du meme cote d'une arete de bord"
        return sy != sx
    def locate(s, x, Jmax=40):
        """renvoie (0,None) si x sommet de la bande, sinon (1,(p,q)) l'arete de bord qui le separe de la bande."""
        x = norm(*x)
        for J in range(0, Jmax):
            for j in ([0] if J == 0 else [J, -J]):
                M = s.pw(j)
                for v in s.verts:
                    if act(M, v) == x: return 0, None
                for (p, q) in s.bound:
                    P, Q = act(M, p), act(M, q)
                    if s.beyond(x, P, Q): return 1, (P, Q)
        raise Exception('locate: pas trouve')

@lru_cache(maxsize=None)
def dinf(y):
    """distance de Farey de infini a y (fraction normalisee), recursion dans l'echelle (floor/ceil)."""
    a, b = y
    if b == 0: return 0
    if b == 1: return 1
    n0 = a // b
    best = None
    for n in (n0, n0+1):
        # z = -1/(y-n) = -b/(a-n b)
        z = norm(-b, a-n*b)
        d = 1 + dinf(z)
        if best is None or d < best: best = d
    return best

def dist2(x, p):
    """distance de Farey entre deux fractions."""
    if x == p: return 0
    # g(inf)=p
    a, b = p
    if b == 0: g = (1, 0, 0, 1)
    else:
        # find (c,d) with a d - b c = 1
        _, c0, d0 = egcd(a, b)  # a*c0 + b*d0 = 1 -> take col2 = (-d0, c0)
        g = (a, -d0, b, c0)
    gi = inv(g)
    y = act(gi, x)
    return dinf(y)

def egcd(a, b):
    if b == 0: return (abs(a), (1 if a >= 0 else -1), 0)
    g, x, y = egcd(b, a % b)
    return g, y, x - (a // b) * y

def fdist(S, x):
    """distance de Farey de x a la bande (ensemble E-stable des sommets)."""
    k, e = S.locate(x)
    if k == 0: return 0, None
    p, q = e
    dp, dq = dist2(norm(*x), p), dist2(norm(*x), q)
    return min(dp, dq), (e, dp, dq)

if __name__ == '__main__':
    w = tuple(map(int, sys.argv[1].split(',')))
    E = Eof(w); S = Strip(E)
    print(E, len(S.verts), len(S.tris), len(S.bound))
    print('verts', S.verts)
    print('bound', S.bound)
