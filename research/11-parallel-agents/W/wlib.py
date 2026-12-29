"""Piste W : decomposition de d2 le long du mot d'Euclide. Fonctions exactes (Fraction)."""
import os, sys
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'C'))
from lib import Eof, gmat, cprime, im, cf

def word(g):
    """decomposition g = T^{q1} S T^{q2} S ... T^{qn} S T^{k} (eventuellement -I), comme rho"""
    qs = []; sgn = 1
    while g[2]:
        q = g[0]//g[2]; qs.append(q); g = im((0,1,-1,0), im((1,-q,0,1), g))
    if g[0] < 0: sgn = -1; g = tuple(-x for x in g)
    return qs, g[1], sgn

def QZT(q, x, y):
    """Q_{Z(T^q)}(x,y) = sum_{j<q} Q_{Z(T)}(x+jy,y), Q_{Z(T)}=x^2+xy-y^2/2 (q entier quelconque)"""
    # formule fermee : polynome en q
    x = Fr(x); y = Fr(y)
    # sum_{j=0}^{q-1} (x+(j+1/2)y)^2 - 3y^2/4 ; S2(q)=sum j^2, S1
    S1 = Fr(q*(q-1), 2); S2 = Fr((q-1)*q*(2*q-1), 6)
    a = x + y/2
    return q*a*a + 2*a*y*S1 + y*y*S2 - Fr(3,4)*q*y*y

def phi(g):
    """phi(g) = Q_{Z(g)}(e1), Z(g)=g^{-1}y(g), calcule le long du mot (somme de termes locaux)"""
    qs, k, sgn = word(g)
    # mot : T^{q1} S ... T^{qn} S T^k ; Q_{Z(g1 g2)}(v) = Q_{Z(g1)}(g2 v) + Q_{Z(g2)}(v), Z(S)=0, Z(-I)=0
    v = (1, 0); tot = QZT(k, *v); v = (v[0]+k*v[1], v[1])
    for q in reversed(qs):
        v = (-v[1], v[0])          # S
        tot += QZT(q, *v); v = (v[0]+q*v[1], v[1])
    return tot

def phi_terms(g):
    """liste des termes locaux (q_j, vecteur s_j=(x,y) avant T^{q_j}, terme)"""
    qs, k, sgn = word(g)
    v = (1, 0); out = [(k, v, QZT(k, *v))]; v = (v[0]+k*v[1], v[1])
    for q in reversed(qs):
        v = (-v[1], v[0]); out.append((q, v, QZT(q, *v))); v = (v[0]+q*v[1], v[1])
    return out

def mat(g): return [[g[0], g[1]], [g[2], g[3]]]
def mm(A, B): return [[A[i][0]*B[0][j]+A[i][1]*B[1][j] for j in (0,1)] for i in (0,1)]
def mv(A, v): return (A[0][0]*v[0]+A[0][1]*v[1], A[1][0]*v[0]+A[1][1]*v[1])
def det(v, w): return v[0]*w[1]-v[1]*w[0]

def yof(g):
    """y(g) (cocycle droit, y(S)=0, y(T)=(1/2,1;1,1/2)) via Z : y(g)=g Z(g) ; Z calcule matriciellement"""
    qs, k, sgn = word(g)
    ZT = [[Fr(-1,2), Fr(1,2)], [Fr(1), Fr(1,2)]]
    def ZTq(q):
        Tq = [[1, q], [0, 1]]; Tmq = [[1, -q], [0, 1]]
        # Z(T^q) = sum_{j} T^{-j} Z(T) T^{j}, j=0..q-1 (q>0) ; q<0 : Z(T^q) = -T^{-q}... use relation Z(T^{-1})=-T Z(T) T^{-1}
        Z = [[Fr(0)]*2 for _ in range(2)]
        if q >= 0:
            for j in range(q):
                Z = [[Z[i][l] + mm(mm([[1,-j],[0,1]], ZT), [[1,j],[0,1]])[i][l] for l in (0,1)] for i in (0,1)]
        else:
            for j in range(1, -q+1):
                Z = [[Z[i][l] - mm(mm([[1,j],[0,1]], ZT), [[1,-j],[0,1]])[i][l] for l in (0,1)] for i in (0,1)]
        return Z
    # Z(g1 g2) = g2^{-1} Z(g1) g2 + Z(g2)
    G = [[1,0],[0,1]]; Z = [[Fr(0)]*2 for _ in range(2)]
    def app(G, Z, X, ZX):
        Xi = [[X[1][1], -X[0][1]], [-X[1][0], X[0][0]]]
        Z2 = mm(mm(Xi, Z), X); Z2 = [[Z2[i][l] + ZX[i][l] for l in (0,1)] for i in (0,1)]
        return mm(G, X), Z2
    zero = [[Fr(0)]*2 for _ in range(2)]
    for q in qs:
        G, Z = app(G, Z, [[1,q],[0,1]], ZTq(q)); G, Z = app(G, Z, [[0,-1],[1,0]], zero)
    if sgn < 0: G = [[-x for x in r] for r in G]
    G, Z = app(G, Z, [[1,k],[0,1]], ZTq(k))
    return mm(G, Z), G

def d2_decomp(E, m, e, N):
    """d2 = m*(t + phi(g') - phi(g)) + det(y(h)W f, f') + 2 det(f,f') ; renvoie (d2, morceaux)"""
    cp = cprime(E, m, e, N)
    if cp is None: return None
    a = ((E[0]-1)*e + E[1]*N)//m; b = (E[2]*e + (E[3]-1)*N)//m   # f' = A f/m, non normalise
    g = gmat(e, N); gp = gmat(a, b) if (b > 0 or (b == 0 and a > 0)) else tuple(-x for x in gmat(-a, -b))
    f = (g[0], g[2]); f2 = (g[1], g[3]); fp = (gp[0], gp[2]); f2p = (gp[1], gp[3])
    A = [[E[0]-1, E[1]], [E[2], E[3]-1]]
    Af2 = mv(A, f2)
    t = Fr(det(Af2, f2p), m)
    h = im(E, (0,1,1,0)); yh, H = yof(h)
    B = mm(yh, [[0,1],[1,0]])
    hterm = det(mv(B, f), fp); two = 2*det(f, fp)
    pg = phi(g); pgp = phi(gp)
    d2 = m*(t + pgp - pg) + hterm + two
    return d2, dict(t=t, phig=pg, phigp=pgp, hterm=hterm, two=two, cp=cp)

# ---------- forme fermee ----------
def Psi(e, N):
    """Psi(c) = phi(g) - d/N, g=(e,b;N,d) ; pair en (e,N)"""
    if N < 0 or (N == 0 and e < 0): e, N = -e, -N
    g = gmat(e, N); return phi(g) - Fr(g[3], N)

def Yh_matrix(E):
    h = im(E, (0,1,1,0)); yh, H = yof(h)
    Hi = [[H[1][1], -H[0][1]], [-H[1][0], H[0][0]]]
    return mm(yh, Hi)          # Y(h) = y(h) h^{-1}

def d2_closed(E, m, e, N, Yh=None):
    """d2 = m[Psi(c') - Psi(c)] + det(Y(h) E f, f') + 2 det(f, f') - E21/(N N'),  f'=(E-I)f/m non normalise"""
    a = (E[0]-1)*e + E[1]*N; b = E[2]*e + (E[3]-1)*N
    if a % m or b % m: return None
    a //= m; b //= m
    from math import gcd
    if gcd(a, b) != 1: return None
    if b == 0 or N == 0:
        r = d2_decomp(E, m, e, N); return r[0], None     # c' ou c a l'infini : forme avec t
    if Yh is None: Yh = Yh_matrix(E)
    f = (e, N); fp = (a, b); F = (E[0]*e+E[1]*N, E[2]*e+E[3]*N)
    q = det(mv(Yh, F), fp) + 2*det(f, fp)
    return m*(Psi_cf(a, b) - Psi_cf(e, N)) + q - Fr(E[2], N*b), q

# ---------- somme sur la fraction continue reguliere ----------
def cf_terms(e, N):
    """c=e/N=[a0;a1..an], restes x0=e, x1=N, x_{k+2}=x_k-a_k x_{k+1}, x_{n+1}=1, x_{n+2}=0.
    Psi(c) = sum_k (-1)^k a_k [(x_k^2+x_k x_{k+2}+x_{k+2}^2)/3 - 5/6 x_{k+1}^2] - sum_{k<n} (-1)^k/(x_{k+1}x_{k+2})
    renvoie (liste des termes locaux L_k (avec signe), terme rationnel minuscule)"""
    if N < 0: e, N = -e, -N
    x = [e, N]; a = []
    while x[-1]:
        q = x[-2]//x[-1]; a.append(q); x.append(x[-2]-q*x[-1])
    n = len(a)-1; L = []; tiny = Fr(0)
    for k in range(n+1):
        L.append((-1)**k * a[k] * (Fr(x[k]**2 + x[k]*x[k+2] + x[k+2]**2, 3) - Fr(5, 6)*x[k+1]**2))
        if k < n: tiny -= Fr((-1)**k, x[k+1]*x[k+2])
    return a, L, tiny

def Psi_cf(e, N):
    a, L, t = cf_terms(e, N); return sum(L) + t
