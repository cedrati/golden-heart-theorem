"""B3 toolkit (agent B3). Exact sympy. Conventions:
rho(S)=(0,-1;1,0), rho(T)=(u,1;0,1/u), K0=(d,1;1,-d), d=u-1/u, W=(0,1;1,0).
pi: B3 -> SL2(Z), sigma1 -> T=(1,1;0,1), sigma2 -> S T S^-1 = L^-1 = (1,0;-1,1).
Reduced Burau (one standard convention): psi(s1)=(-t,1;0,1), psi(s2)=(1,0;t,-t).
Braid words: list of nonzero ints, +i = sigma_i, -i = sigma_i^-1."""
import sympy as sp
u, t = sp.symbols('u t')
d = u - 1/u
N6 = sp.expand(d**2 + 1)
rS = sp.Matrix([[0, -1], [1, 0]]); rT = sp.Matrix([[u, 1], [0, 1/u]])
K0 = sp.Matrix([[d, 1], [1, -d]]); W = sp.Matrix([[0, 1], [1, 0]])
Tz = sp.Matrix([[1, 1], [0, 1]]); Sz = sp.Matrix([[0, -1], [1, 0]])
L = sp.Matrix([[1, 0], [1, 1]])
s1z, s2z = Tz, Sz * Tz * Sz.inv()
ps1 = sp.Matrix([[-t, 1], [0, 1]]); ps2 = sp.Matrix([[1, 0], [t, -t]])
rs1, rs2 = rT, sp.simplify(rS * rT * rS.inv())

def S(M): return M.applyfunc(lambda e: sp.factor(sp.simplify(e)))
_inv = {}
def _ginv(g):
    k = tuple(g)
    if k not in _inv: _inv[k] = g.inv().applyfunc(lambda e: sp.expand(sp.simplify(e)))
    return _inv[k]
def ev(word, g1, g2):
    M = sp.eye(2)
    for x in word:
        g = g1 if abs(x) == 1 else g2
        M = (M * (g if x > 0 else _ginv(g))).applyfunc(sp.expand)
    return M
def piZ(word): return ev(word, s1z, s2z)
def burau(word): return ev(word, ps1, ps2)
def rhoB(word): return ev(word, rs1, rs2.applyfunc(sp.expand))
def esum(word): return sum(1 if x > 0 else -1 for x in word)
def perm(word):
    p = [0, 1, 2]                      # p[pos] = strand at position pos
    for x in word:
        i = abs(x) - 1; p[i], p[i+1] = p[i+1], p[i]
    return tuple(p)
def cycles(p):
    seen, c = set(), 0
    for i in range(3):
        if i not in seen:
            c += 1; j = i
            while j not in seen: seen.add(j); j = p[j]
    return c
def linking(word):
    """pairwise sums of crossing signs /2 (pure braid -> linking numbers)"""
    p = [0, 1, 2]; acc = {}
    for x in word:
        i = abs(x) - 1; a, b = sorted((p[i], p[i+1]))
        acc[(a, b)] = acc.get((a, b), 0) + (1 if x > 0 else -1)
        p[i], p[i+1] = p[i+1], p[i]
    return {k: sp.Rational(v, 2) for k, v in acc.items()}
def E0_of(wordc):
    M = sp.eye(2)
    for c in wordc: M = M * sp.Matrix([[c, 1], [1, 0]])
    return -M
def h_braid(wordc):
    """lift of h0 = E0 W = -T^c1 L^c2 T^c3 ... (odd length): Delta^2 * s1^c1 s2^-c2 s1^c3 ..."""
    w = [1, 2, 1, 2, 1, 2]
    for k, c in enumerate(wordc): w += ([1] * c if k % 2 == 0 else [-2] * c)
    return w
def class_braid(wordc):
    """lift of E0^2 = (T^c1 L^c2 ... T^ck)(L^c1 T^c2 ... L^ck): cyclically alternating, no Delta power"""
    w = []
    for k, c in enumerate(list(wordc) + list(wordc)):
        first = (k < len(wordc))
        par = k % 2 if first else (k - len(wordc)) % 2
        isT = (par == 0) if first else (par == 1)
        w += ([1] * c if isT else [-2] * c)
    return w
# ---------- Garside normal form in B3 (simple elements = permutations of S3) ----------
from itertools import permutations
def pmul(a, b): return tuple(a[b[i]] for i in range(3))   # a after... we use words below instead
def length(p): return sum(1 for i in range(3) for j in range(i+1, 3) if p[i] > p[j])
def sgen(i): p = [0, 1, 2]; p[i], p[i+1] = p[i+1], p[i]; return tuple(p)
def comp(a, b):  # product a*b as braids (a then b): permutation as position map composed
    return tuple(a[b[k]] for k in range(3))
def rdesc(p): return {i for i in range(2) if length(comp(p, sgen(i))) < length(p)}
def ldesc(p): return {i for i in range(2) if length(comp(sgen(i), p)) < length(p)}
DELTA = (2, 1, 0)
def garside(word):
    """returns (inf, list of simple factors (perms), sup) of the braid"""
    N = 0; pos = []
    for x in word:                       # s_i^-1 = Delta^-1 * (Delta s_i^-1) ; push Delta^-1 left
        if x > 0: pos.append(x)
        else:
            i = -x; comp_ = [1, 2] if i == 1 else [2, 1]    # Delta s1^-1 = s1 s2, Delta s2^-1 = s2 s1
            pos = [3 - y for y in pos]; N += 1; pos += comp_
    # signs: pos letters after flips are positive generators
    F = []
    for x in pos:
        F.append(sgen(x - 1))
        k = len(F) - 1
        changed = True
        while changed:
            changed = False
            for j in range(len(F) - 1, 0, -1):
                A, B = F[j-1], F[j]
                for i in ldesc(B):
                    if i not in rdesc(A):
                        F[j-1] = comp(A, sgen(i)); F[j] = comp(sgen(i), B); changed = True; break
            F = [f for f in F if f != (0, 1, 2)]
    inf = -N
    while F and F[0] == DELTA: F.pop(0); inf += 1
    return inf, F, inf + len(F)
