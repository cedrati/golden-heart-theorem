"""Agent MF : cocycle d'Eisenstein de poids 4 (valeurs dans V2 = formes quadratiques binaires),
groupe de congruence Gamma' = SL2(Z) cap R^{-1} SL2(Z) R, R = (E-I)/m, et cocycle C~ dont d2 est la primitive.
Tout est exact (Fraction).  Convention : forme = triple (A,B,C) <-> A x^2 + B xy + C y^2 ;
action a droite (Q|h)(v) = Q(h v) ; cocycle P_{gh} = P_g|h + P_h, P_S = 0, P_T = x^2 + xy - y^2/2
(c'est Q_{Z(g)} de l'agent W : phi(g) = P_g(1,0))."""
import os, sys
from fractions import Fraction as Fr
from math import gcd
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'W'))
sys.path.insert(0, os.path.join(HERE, '..', 'C'))

def mul(g, h):
    return (g[0]*h[0]+g[1]*h[2], g[0]*h[1]+g[1]*h[3], g[2]*h[0]+g[3]*h[2], g[2]*h[1]+g[3]*h[3])
def inv(g):  # inverse (det quelconque, rationnel)
    d = g[0]*g[3]-g[1]*g[2]
    return (Fr(g[3])/d, Fr(-g[1])/d, Fr(-g[2])/d, Fr(g[0])/d)
def app(g, v): return (g[0]*v[0]+g[1]*v[1], g[2]*v[0]+g[3]*v[1])
def det(v, w): return v[0]*w[1]-v[1]*w[0]
S = (0, -1, 1, 0); Sinv = (0, 1, -1, 0)
def Tq(q): return (1, q, 0, 1)

def act(Q, h):
    """(Q|h)(x,y) = Q(h11 x + h12 y, h21 x + h22 y)"""
    A, B, C = Q; a, b, c, d = h
    return (A*a*a + B*a*c + C*c*c,
            2*A*a*b + B*(a*d+b*c) + 2*C*c*d,
            A*b*b + B*b*d + C*d*d)
def add(P, Q): return (P[0]+Q[0], P[1]+Q[1], P[2]+Q[2])
def sub(P, Q): return (P[0]-Q[0], P[1]-Q[1], P[2]-Q[2])
def scal(k, P): return (k*P[0], k*P[1], k*P[2])
def ev(Q, v): return Q[0]*v[0]*v[0] + Q[1]*v[0]*v[1] + Q[2]*v[1]*v[1]
ZERO = (Fr(0), Fr(0), Fr(0))

def PT(q):
    """P_{T^q} = sum_{j<q} P_T|T^j  (polynome en q, valable pour tout entier q)"""
    return (Fr(q), Fr(q*q), Fr((q-1)*q*(q+1), 3) - Fr(q, 2))

def P(g):
    """cocycle d'Eisenstein P_g pour g dans SL2(Z), par le mot g = T^{q1} S T^{q2} S ... (+-) T^k"""
    g = tuple(int(x) for x in g)
    qs = []; tails = []
    while g[2]:
        q = g[0]//g[2]
        g = mul(Sinv, mul(Tq(-q), g)); qs.append(q); tails.append(g)
    if g[0] < 0: g = tuple(-x for x in g)
    tot = PT(g[1])
    for q, t in zip(qs, tails):
        tot = add(tot, act(PT(q), mul(S, t)))   # P_{T^q S t} = P_{T^q}|(S t) + P_t
    return tot

# ---------------- classe E, matrice R, partenaire ----------------
def setup(word):
    from lib import Eof
    E = Eof(word)
    m2 = -(E[0]+E[3])
    import math
    m = math.isqrt(m2); assert m*m == m2 and (E[0]-1)*(E[3]-1)-E[1]*E[2] == m*m
    A = (E[0]-1, E[1], E[2], E[3]-1)
    R = tuple(Fr(x, m) for x in A)
    from wlib import Yh_matrix
    Yh = Yh_matrix(E); Yh = (Yh[0][0], Yh[0][1], Yh[1][0], Yh[1][1])
    # q(v) = det(Y(h) E v, R v) + 2 det(v, R v), forme quadratique
    def qv(v):
        return det(app(Yh, app(E, v)), app(R, v)) + 2*det(v, app(R, v))
    pts = [(1, 0), (0, 1), (1, 1)]
    a0, c0, s = [qv(p) for p in pts]
    q = (a0, s - a0 - c0, c0)
    return dict(E=E, m=m, A=A, R=R, q=q, Yh=Yh)

def admissible(cl, f):
    fp = app(cl['A'], f); m = cl['m']
    if fp[0] % m or fp[1] % m: return False
    return gcd(fp[0]//m, fp[1]//m) == 1 and gcd(*f) == 1

def gof(f):
    """g dans SL2(Z) avec g e1 = f"""
    e, N = f
    def eg(a, b):
        if b == 0: return (a, 1, 0)
        g_, x, y = eg(b, a % b); return (g_, y, x-(a//b)*y)
    g_, x, y = eg(e, N)   # e x + N y = g_ = +-1
    if g_ == -1: x, y = -x, -y
    return (e, -y, N, x)

def d2(cl, f):
    """d2 = m t + m (phi(g') - phi(g)) + q(f), g e1 = f, R g = g' T^t (formule de W, sans normalisation)"""
    R = cl['R']; m = cl['m']
    g = gof(f)
    fp = app(R, f); assert all(x.denominator == 1 for x in fp)
    fp = (int(fp[0]), int(fp[1]))
    gp0 = gof(fp)
    Rg2 = app(R, (g[1], g[3]))
    # R g e2 = gp0 e2 + t fp
    diff = (Rg2[0]-gp0[1], Rg2[1]-gp0[3])
    t = diff[0]/fp[0] if fp[0] else diff[1]/fp[1]
    assert diff == (t*fp[0], t*fp[1])
    return m*t + m*(P(gp0)[0] - P(g)[0]) + ev(cl['q'], f)

def inGammaR(cl, g):
    """g dans Gamma' = {g in SL2(Z) : R g R^{-1} in SL2(Z)}"""
    R = cl['R']; h = mul(mul(R, g), inv(R))
    return all(Fr(x).denominator == 1 for x in h)

def conjR(cl, g):
    R = cl['R']; h = mul(mul(R, g), inv(R)); return tuple(int(x) for x in h)

def Ctilde(cl, g):
    """C~_g = m (P^R_g - P_g) + (q|g - q),  P^R_g = P_{R g R^{-1}} | R"""
    m = cl['m']; R = cl['R']
    PR = act(P(conjR(cl, g)), R)
    return add(scal(m, sub(PR, P(g))), sub(act(cl['q'], g), cl['q']))
