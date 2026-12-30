"""Exact check of a starting point c = e/N for the matrix E (det -1): det(M v_c, v_c') == 0 as a Laurent polynomial,
M = rho(EW)K0 - I, c' = (E - I)c, exactly as in adn.cusp_search but over Q(u) (pari) instead of modulo 2^61-1."""
from cypari import pari
from math import gcd
u = pari('u'); D = u - 1/u
def T(k): return pari.matrix(2, 2, [u**k, (u**k - u**(-k))/D, 0, u**(-k)])
S_ = pari.matrix(2, 2, [0, -1, 1, 0])
def im(A, B): return (A[0]*B[0]+A[1]*B[2], A[0]*B[1]+A[1]*B[3], A[2]*B[0]+A[3]*B[2], A[2]*B[1]+A[3]*B[3])
def rho(M):
    R = pari.matrix(2, 2, [1, 0, 0, 1])
    while M[2]:
        q = M[0]//M[2]; R = R*T(q)*pari.matrix(2, 2, [0, -1, 1, 0]); M = im((0, 1, -1, 0), im((1, -q, 0, 1), M))
    if M[0] < 0: R = -R; M = tuple(-x for x in M)
    return R*T(M[1])
def g(e, N):
    if N == 0: return (e, 0, 0, e)
    if N == 1: return (e, -1, 1, 0)
    y = pow(e % N, -1, N); return (e, (e*y-1)//N, N, y)
def check(E, m, e, N):
    a = (E[0]-1)*e + E[1]*N; b = E[2]*e + (E[3]-1)*N
    assert a % m == 0 and b % m == 0 and gcd(a, b) == m
    a //= m; b //= m
    if b < 0: a, b = -a, -b
    R = rho(im(E, (0, 1, 1, 0)))
    M = pari.matrix(2, 2, [R[0,0]*D+R[0,1]-1, R[0,0]-R[0,1]*D, R[1,0]*D+R[1,1], R[1,0]-R[1,1]*D-1])
    A = rho(g(e, N)); B = rho(g(a, b))
    x = M[0,0]*A[0,0] + M[0,1]*A[1,0]; y = M[1,0]*A[0,0] + M[1,1]*A[1,0]
    return pari.simplify(x*B[1,0] - y*B[0,0]) == 0, (a, b)
