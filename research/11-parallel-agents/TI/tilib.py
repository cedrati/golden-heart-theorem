"""TI toolkit: fast exact Theta(q) for a class word, q = u^2.
rho(T)^c = (u^c, [c]; 0, u^-c), rho(L)^c = (u^c, 0; [c], u^-c)  (L = S^-1 T^-1 S), rho(-I) = -I,
h0 = -T^c1 L^c2 T^c3 ... T^ck,  Theta = -tr(rho(h0) K0)/N6, K0 = (d,1;1,-d), d = u - 1/u, N6 = d^2+1.
Laurent polys in u: dict exponent -> int. Checked against B3/b3lib (sympy) in ti2_theta.py."""
from collections import defaultdict
def padd(*ps):
    r = defaultdict(int)
    for p in ps:
        for k, v in p.items(): r[k] += v
    return {k: v for k, v in r.items() if v}
def pneg(p): return {k: -v for k, v in p.items()}
def pmul(p, q):
    r = defaultdict(int)
    for a, x in p.items():
        for b, y in q.items(): r[a+b] += x*y
    return {k: v for k, v in r.items() if v}
def qint(c): return {c-1-2*j: 1 for j in range(c)}           # [c] = (u^c - u^-c)/(u - u^-1)
def mmul(A, B):
    return [padd(pmul(A[0], B[0]), pmul(A[1], B[2])), padd(pmul(A[0], B[1]), pmul(A[1], B[3])),
            padd(pmul(A[2], B[0]), pmul(A[3], B[2])), padd(pmul(A[2], B[1]), pmul(A[3], B[3]))]
def rho_h0(w):
    M = [{0: 1}, {}, {}, {0: 1}]
    for i, c in enumerate(w):
        B = [{c: 1}, qint(c), {}, {-c: 1}] if i % 2 == 0 else [{c: 1}, {}, qint(c), {-c: 1}]
        M = mmul(M, B)
    return [pneg(x) for x in M]
def pdiv_exact(p, q):
    """exact division of Laurent polys; leading coeff of q must be +-1; asserts exactness"""
    p = dict(p); qt = max(q); ql = q[qt]; res = {}
    n = (max(p) - min(p)) - (qt - min(q)) + 1 if p else 0
    for _ in range(max(n, 0)):
        if not p: break
        top = max(p); f = p[top] * ql; k = top - qt; res[k] = f
        for e, v in q.items():
            p[e+k] = p.get(e+k, 0) - f*v
            if p[e+k] == 0: del p[e+k]
    assert not p, 'not exact'
    return res
D = {1: 1, -1: -1}; N6 = {2: 1, 0: -1, -2: 1}
def theta(w):
    M = rho_h0(w)
    K0 = [D, {0: 1}, {0: 1}, pneg(D)]
    tr = padd(pmul(M[0], K0[0]), pmul(M[1], K0[2]), pmul(M[2], K0[1]), pmul(M[3], K0[3]))
    return pneg(pdiv_exact(tr, N6))
def to_q(p):
    assert all(k % 2 == 0 for k in p); return {k//2: v for k, v in p.items()}
