# Independent implementation (audit D). Laurent polynomials in u as dict {exp: coeff}.
from fractions import Fraction
from math import gcd

def padd(a, b, c=1):
    r = dict(a)
    for k, v in b.items():
        r[k] = r.get(k, 0) + c * v
        if r[k] == 0: del r[k]
    return r
def pmul(a, b):
    r = {}
    for i, x in a.items():
        for j, y in b.items():
            r[i+j] = r.get(i+j, 0) + x*y
    return {k: v for k, v in r.items() if v}
def pbar(a): return {-k: v for k, v in a.items()}
def pev(a, x):  # evaluate in a ring supporting * and **(-1)
    return sum((v * x**k for k, v in a.items()), 0)
ONE = {0: 1}; ZERO = {}
def mmul(A, B, mul, add):
    return [[add(mul(A[i][0], B[0][j]), mul(A[i][1], B[1][j])) for j in (0, 1)] for i in (0, 1)]

def qint(n):  # [n] = (u^n - u^-n)/(u - u^-1)
    if n == 0: return {}
    s = 1 if n > 0 else -1; n = abs(n)
    return {k * 1: s for k in range(-(n-1), n, 2)}

def decompose(g):
    """g integer 2x2 det 1 -> list of ('T',n) / ('S',) / ('-',) with g = product."""
    a, b, c, d = g
    assert a*d - b*c == 1, g
    ops = []
    while c != 0:
        q = a // c
        # g = T^q S g',  g' = S^{-1} T^{-q} g
        a2, b2 = a - q*c, b - q*d
        a, b, c, d = c, d, -a2, -b2
        ops += [('T', q), ('S',)]
    if a == 1: ops += [('T', b)]
    else:
        assert a == -1; ops += [('-',), ('T', -b)]  # (-1,b;0,-1) = -T^{-b}
    return ops

def rho_poly(g):
    R = [[ONE, ZERO], [ZERO, ONE]]
    for op in decompose(g):
        if op[0] == 'T':
            n = op[1]; X = [[{n: 1}, qint(n)], [ZERO, {-n: 1}]]
        elif op[0] == 'S':
            X = [[ZERO, {0: -1}], [ONE, ZERO]]
        else:
            X = [[{0: -1}, ZERO], [ZERO, {0: -1}]]
        R = mmul(R, X, pmul, padd)
    return R

def rho_num(g, u, one=1):
    """numeric evaluation in a field: u element, needs u**-1."""
    ui = one / u if not isinstance(u, int) else None
    R = [[one, 0*one], [0*one, one]]
    d = u - ui
    for op in decompose(g):
        if op[0] == 'T':
            n = op[1]; un = u**n; uin = ui**n
            X = [[un, (un - uin) / d], [0*one, uin]]
        elif op[0] == 'S':
            X = [[0*one, -one], [one, 0*one]]
        else:
            X = [[-one, 0*one], [0*one, -one]]
        R = mmul(R, X, lambda x, y: x*y, lambda x, y: x+y)
    return R

def imul(A, B):
    return (A[0]*B[0]+A[1]*B[2], A[0]*B[1]+A[1]*B[3], A[2]*B[0]+A[3]*B[2], A[2]*B[1]+A[3]*B[3])
def iinv(A):  # det +-1
    det = A[0]*A[3]-A[1]*A[2]
    return (A[3]*det, -A[1]*det, -A[2]*det, A[0]*det)
W = (0, 1, 1, 0)
S = (0, -1, 1, 0); T = (1, 1, 0, 1)

def Eof(word):
    E = (1, 0, 0, 1)
    for a in word: E = imul(E, (a, 1, 1, 0))
    return tuple(-t for t in E)

def K0_poly():
    return [[{1: 1, -1: -1}, ONE], [ONE, {1: -1, -1: 1}]]
def M_poly(h):
    R = mmul(rho_poly(h), K0_poly(), pmul, padd)
    R[0][0] = padd(R[0][0], ONE, -1); R[1][1] = padd(R[1][1], ONE, -1)
    return R
def det_poly(M): return padd(pmul(M[0][0], M[1][1]), pmul(M[0][1], M[1][0]), -1)

def complete(a, s):
    """integer matrix det 1 with first column (a,s)"""
    if s == 0:
        assert abs(a) == 1; return (a, 0, 0, a)
    g, x, y = egcd(a, s)  # a x + s y = g
    assert abs(g) == 1
    # (a, b; s, d) with a d - b s = 1 : d = x/g, b = -y/g
    return (a, -y*g, s, x*g)
def egcd(a, b):
    if b == 0: return (a, 1, 0)
    g, x, y = egcd(b, a % b)
    return (g, y, x - (a // b) * y)

def J_poly(A):  # second coordinate of rho(A) w, w=(1,-delta)
    R = rho_poly(A); dl = {1: 1, -1: -1}
    return padd(R[1][0], pmul(R[1][1], dl), -1)
def Sig_poly(B): return rho_poly(B)[1][0]

def unit_ratio(p, q):
    """return (sign,k) if p = sign*u^k*q, else None"""
    if not p or not q or len(p) != len(q): return None
    kp, kq = min(p), min(q); k = kp - kq
    for s in (1, -1):
        if all(p.get(e + k, 0) == s * v for e, v in q.items()): return (s, k)
    return None

from math import isqrt
def class_word(E):
    """E det -1, trace -m^2 (or any hyperbolic). Returns canonical cyclic word of P=-E (or E if trace>0)."""
    P = E if E[0]+E[3] > 0 else tuple(-t for t in E)
    a, b, c, d = P; t = a + d; det = a*d - b*c
    D = t*t - 4*det
    r = isqrt(D); assert r*r != D
    p, q = a - d, 2*c
    assert (D - p*p) % q == 0
    seen = {}; terms = []
    while (p, q) not in seen:
        seen[(p, q)] = len(terms)
        if q > 0: k = (p + r) // q
        else: k = -((p + r) // (-q)) - 1
        terms.append(k)
        p = k*q - p; q = (D - p*p) // q
    per = terms[seen[(p, q)]:]
    # primitive period
    n = len(per)
    for L in range(1, n+1):
        if n % L == 0 and per[:L]*(n//L) == per: per = per[:L]; break
    # find power j with matching trace and det
    Mx = (1, 0, 0, 1); j = 0
    pw = (1, 0, 0, 1)
    for x in per: pw = imul(pw, (x, 1, 1, 0))
    while True:
        j += 1; Mx = imul(Mx, pw)
        tr = Mx[0]+Mx[3]; dt = Mx[0]*Mx[3]-Mx[1]*Mx[2]
        if tr == t and dt == det: break
        assert tr < t + 1 or j < 1000, (E, per)
        if tr > t: raise ValueError(('no power', E, per))
    w = per * j
    rots = [tuple(w[i:] + w[:i]) for i in range(len(w))]
    return min(rots)

class Ring:
    """K[u]/(F), F list low->high monic (leading 1), K = Q (l=0) or F_l"""
    def __init__(self, F, l=0):
        self.l = l; self.n = len(F) - 1
        if l: F = [c % l for c in F]
        assert F[-1] == 1
        self.F = F
    def norm(self, c): return c % self.l if self.l else c
    def red(self, p):
        p = list(p); n = self.n; F = self.F
        while len(p) > n:
            t = p.pop()
            if t:
                L = len(p)
                for i in range(n): p[L-n+i] = self.norm(p[L-n+i] - t*F[i])
        p = [self.norm(c) for c in p] + [0]*(n - len(p))
        return tuple(p)
    def mul(self, a, b):
        r = [0]*(len(a)+len(b)-1)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    if y: r[i+j] += x*y
        return self.red(r)
    def add(self, a, b): return tuple(self.norm(x+y) for x, y in zip(a, b))
    def neg(self, a): return tuple(self.norm(-x) for x in a)
    def const(self, c): return self.red([c])
    def u(self): return self.red([0, 1])
    def uinv(self):
        # F = u*G + F0, so u^{-1} = -(G)/F0
        F0 = self.F[0]; assert self.norm(F0) != 0
        inv = (pow(F0, -1, self.l) if self.l else Fraction(1, 1)/F0)
        G = self.F[1:]
        return self.red([self.norm(-c*inv) for c in G])
    def iszero(self, a): return all(c == 0 for c in a)
    def mm(self, A, B):
        return [[self.add(self.mul(A[i][0], B[0][j]), self.mul(A[i][1], B[1][j])) for j in (0, 1)] for i in (0, 1)]
    def mpow(self, A, n):
        R = [[self.const(1), self.const(0)], [self.const(0), self.const(1)]]
        while n:
            if n & 1: R = self.mm(R, A)
            A = self.mm(A, A); n >>= 1
        return R
    def rho(self, g):
        O, I = self.const(0), self.const(1)
        U, V = self.u(), self.uinv()
        Tm = [[U, I], [O, V]]; Tinv = [[V, self.neg(I)], [O, U]]
        Sm = [[O, self.neg(I)], [I, O]]; Mi = [[self.neg(I), O], [O, self.neg(I)]]
        R = [[I, O], [O, I]]
        for op in decompose(g):
            if op[0] == 'T':
                n = op[1]; X = self.mpow(Tm, n) if n >= 0 else self.mpow(Tinv, -n)
            elif op[0] == 'S': X = Sm
            else: X = Mi
            R = self.mm(R, X)
        return R
    def M(self, h):
        U, V = self.u(), self.uinv(); dl = self.add(U, self.neg(V)); I = self.const(1)
        K0 = [[dl, I], [I, self.neg(dl)]]
        R = self.mm(self.rho(h), K0)
        R[0][0] = self.add(R[0][0], self.neg(I)); R[1][1] = self.add(R[1][1], self.neg(I))
        return R
    def det(self, M): return self.add(self.mul(M[0][0], M[1][1]), self.neg(self.mul(M[0][1], M[1][0])))
