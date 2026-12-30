"""GAP-LEAN : calcul de rho mod (u-1)^3 (u = 1+x), comme dans lean/GapFamilies.lean."""
import sys, os
from fractions import Fraction as Fr
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'GAP'))
from math import gcd
# element of R = Q[x]/x^3 : tuple (a,b,c)
def rm(p, q): return (p[0]*q[0], p[0]*q[1]+p[1]*q[0], p[0]*q[2]+p[1]*q[1]+p[2]*q[0])
def ra(p, q): return tuple(x+y for x, y in zip(p, q))
def rs(p, q): return tuple(x-y for x, y in zip(p, q))
def rc(n): return (n, 0, 0)
U = (1, 1, 0); V = (1, -1, 1)
def mm(A, B):
    return [[ra(rm(A[i][0], B[0][j]), rm(A[i][1], B[1][j])) for j in range(2)] for i in range(2)]
I2 = [[rc(1), rc(0)], [rc(0), rc(1)]]
S = [[rc(0), rc(-1)], [rc(1), rc(0)]]; Si = [[rc(0), rc(1)], [rc(-1), rc(0)]]
T = [[U, rc(1)], [rc(0), V]]; Ti = [[V, rc(-1)], [rc(0), U]]
def Tn(n):
    M = I2
    for _ in range(abs(n)): M = mm(M, T if n > 0 else Ti)
    return M
# integer matrices
def zm(A, B): return [[A[i][0]*B[0][j]+A[i][1]*B[1][j] for j in range(2)] for i in range(2)]
ZS = [[0, -1], [1, 0]]; ZT = lambda n: [[1, n], [0, 1]]
# words : list of ('S',e) / ('T',n)
def rep(w):
    M = I2
    for g, n in w:
        if g == 'S':
            for _ in range(n % 4): M = mm(M, S)
        else: M = mm(M, Tn(n))
    return M
def mat(w):
    M = [[1, 0], [0, 1]]
    for g, n in w:
        if g == 'S':
            for _ in range(n % 4): M = zm(M, ZS)
        else: M = zm(M, ZT(n))
    return M
def word_of(M):
    """mot (S,T) de M dans SL2(Z) : M = T^a1 S T^a2 S ... """
    a, b, c, d = M[0][0], M[0][1], M[1][0], M[1][1]
    assert a*d - b*c == 1
    w = []
    # reduce column (a,c) by Euclid : M = T^q S M'
    while c != 0:
        q = a // c  # a = q c + r
        w.append(('T', q)); w.append(('S', 1))
        # M' = S^-1 T^-q M
        a, b, c, d = a - q*c, b - q*d, c, d
        a, b, c, d = c, d, -a, -b
    # now c = 0, a = +-1
    if a == -1: w.append(('S', 2)); a, b, d = 1, -b, -d
    w.append(('T', b))
    assert mat(w) == M, (mat(w), M)
    return w
L0 = [(True, True), (False, True), (True, False), (True, False), (True, False), (True, False), (True, False), (True, False), (True, False), (True, False), (True, False), (True, False), (False, True), (True, False), (True, False), (False, True), (True, False), (True, False), (False, True), (True, False), (True, False), (False, True), (True, False), (True, False), (False, True), (True, False), (True, False), (False, True), (True, False), (True, False), (False, True), (True, False), (True, False), (False, True), (True, False), (True, False), (False, True), (True, False), (True, False), (False, True), (True, False), (True, False), (False, True), (True, False), (True, False), (True, False), (False, True), (False, True), (False, True), (True, True), (True, True)]
hW = [('T' if b else 'S', 1 if s else -1) for b, s in L0]
Rh = rep(hW); assert mat(hW) == [[-232, -575], [-209, -518]]
K7 = rs(U, V)
K0 = [[K7, rc(1)], [rc(1), rs(rc(0), K7)]]
MH = mm(Rh, K0); MH = [[rs(MH[i][j], rc(1 if i == j else 0)) for j in range(2)] for i in range(2)]
def col(M): return (M[0][0], M[1][0])
def D(w, w2):
    v = col(rep(w)); v2 = col(rep(w2))
    Mv = (ra(rm(MH[0][0], v[0]), rm(MH[0][1], v[1])), ra(rm(MH[1][0], v[0]), rm(MH[1][1], v[1])))
    return rs(rm(Mv[0], v2[1]), rm(Mv[1], v2[0]))
E = [[-575, -232], [-518, -209]]
def partner(f):
    x = (E[0][0]-1)*f[0] + E[0][1]*f[1]; y = E[1][0]*f[0] + (E[1][1]-1)*f[1]
    assert x % 28 == 0 and y % 28 == 0; return (x//28, y//28)
def mat_with_col(p, q):
    # find SL2 matrix with first column (p,q)
    # extended gcd
    def eg(a, b):
        if b == 0: return (a, 1, 0)
        g, x, y = eg(b, a % b); return (g, y, x - (a//b)*y)
    g, x, y = eg(p, q)  # p x + q y = g
    assert abs(g) == 1
    x, y = x*g, y*g    # p x + q y = 1 ; matrix (p, -y; q, x)
    return [[p, -y], [q, x]]
def d2_at_f(f):
    fp = partner(f)
    w = word_of(mat_with_col(*f)); w2 = word_of(mat_with_col(*fp))
    r = D(w, w2); assert r[0] == 0 and r[1] == 0, r
    return r[2]
if __name__ == '__main__':
    from gaplib import CLASSES, d2_bhk, f_of_zY
    _, Vc, Qc = CLASSES['twins']
    for zY in [(-107, 15), (-6115, 857), (781, 69), (-757, 31)]:
        f = f_of_zY(Vc, *zY)
        print(zY, f, d2_at_f(f), d2_bhk(Qc, *zY))
