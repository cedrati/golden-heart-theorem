"""Agent AR : route archimedienne.  Bibliotheque.
Reutilise MU/mulib.py (s3, G) et MF/mflib.py (setup, d2, admissible) via sys.path.

Notations (MU4) : pour une classe cl de m = 28, V_cl f = (14 z, Y), x = z/Y et
    d2(f) = Y^2 [H(x) + Q_cl(x,1)],   H(x) = 1120 [196 S3(x/14) - S3(14x)] - 25610 x^3.
On pose A(h,k) = k^2 s3(h,k) (k > 0, gcd(h,k) = 1).  Alors (homogene)
    d2 = 1120 [A(z,14Y) - A(14z,Y)] - 25610 z^3/Y + Q_cl(z,Y).
Reciprocite d'Apostol divisee par hk (h,k > 0 premiers entre eux) :
    A(h,k) + A(k,h) = phi(h,k),   phi(h,k) = -(h^4 + k^4 - 5 h^2 k^2 + 3)/(120 h k),
et A(h + k, k) = A(h,k), A(-h,k) = -A(h,k).  D'ou une formule de type Barkan-Hickerson-Knuth :
    A(h,k) = sum_{i>=1} (-1)^(i-1) phi(r_i, r_{i-1}),  r_0 = k, r_1 = h mod k, r_{i+1} = r_{i-1} mod r_i.
"""
import os, sys
from fractions import Fraction as Fr
from math import gcd
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'MU'))
sys.path.insert(0, os.path.join(HERE, '..', 'MF'))
from mulib import s3, S3          # noqa: E402
import mflib as MF                # noqa: E402

# (mot) : (V_cl, Q_cl), lus dans MU/mu4_classes.py (eux-memes lus dans MF/t5_universal.txt)
CLASSES = {
    'twins':   ((1, 9, 11, 2, 2), (1, -101, 0, 1), (-799680, -7578070, -22673280)),
    'mirror':  ((1, 2, 2, 11, 9), (133, -1, 1, 0), (767760, -7672150, 25551120)),
    'cousin':  ((2, 2, 5, 5, 5), (76, -1, 1, 0), (434280, -2455750, 4631592)),
    'witness': ((1, 1, 1, 2, 1, 2, 1, 2, 6), (1, -136, 0, 1), (-768600, -7685830, -25605720)),
    'c1835':   ((1, 4, 8, 3, 5), (1, -32, 0, 1), (-120120, -162790, -59640)),
    'c1538':   ((1, 5, 3, 8, 4), (110, -1, 1, 0), (621600, -5031430, 13581120)),
}

def phi(h, k):
    return Fr(-(h**4 + k**4 - 5*h*h*k*k + 3), 120*h*k)

def phi_f(h, k):
    h = float(h); k = float(k)
    return -(h**3/k + k**3/h)/120.0 + h*k/24.0 - 1.0/(40.0*h*k)

def chain(h, k):
    """liste [(signe, r_i, r_{i-1})] telle que A(h,k) = sum signe*phi(r_i, r_{i-1})"""
    assert k > 0 and gcd(h, k) == 1
    s = 1
    if h < 0: s, h = -1, -h
    h %= k
    out = []
    a, b = k, h               # (r_{i-1}, r_i)
    while b:
        out.append((s, b, a))
        a, b = b, a % b
        s = -s
    return out

def A_bhk(h, k):
    return sum((sg*phi(p, q) for sg, p, q in chain(h, k)), Fr(0))

def A_f(h, k):
    return sum(sg*phi_f(p, q) for sg, p, q in chain(h, k))

def Qv(Q, z, Y): return Q[0]*z*z + Q[1]*z*Y + Q[2]*Y*Y

def d2_bhk(Q, z, Y):
    """d2 exact (Fraction ; entier si (z,Y) admissible) par la formule BHK a deux chaines"""
    return 1120*(A_bhk(z, 14*Y) - A_bhk(14*z, Y)) - Fr(25610*z**3, Y) + Qv(Q, z, Y)

def d2_float(Q, z, Y):
    return 1120.0*(A_f(z, 14*Y) - A_f(14*z, Y)) - 25610.0*z**3/Y + Qv(Q, z, Y)

def terms(Q, z, Y):
    """decomposition terme a terme : liste de (etiquette, valeur exacte) dont la somme est d2"""
    out = []
    for i, (sg, p, q) in enumerate(chain(z, 14*Y)):
        out.append(('A1.%d' % i, 1120*sg*phi(p, q), (p, q)))
    for i, (sg, p, q) in enumerate(chain(14*z, Y)):
        out.append(('A2.%d' % i, -1120*sg*phi(p, q), (p, q)))
    out.append(('cub', -Fr(25610*z**3, Y), None))
    out.append(('Q', Fr(Qv(Q, z, Y)), None))
    return out

def zY_of_f(V, f):
    y1, Y = V[0]*f[0] + V[1]*f[1], V[2]*f[0] + V[3]*f[1]
    assert y1 % 14 == 0
    return y1//14, Y

def f_of_zY(V, z, Y):
    a, b, c, d = V   # det V = 1
    assert a*d - b*c == 1
    u, v = 14*z, Y
    return (d*u - b*v, -c*u + a*v)

def cf(p, q):
    """fraction continue reguliere de p/q (q > 0)"""
    out = []
    while q:
        a = p//q; out.append(a); p, q = q, p - a*q
    return out

def admissible_zY(z, Y):
    return gcd(z, Y) == 1 and gcd(z*Y, 14) == 1
