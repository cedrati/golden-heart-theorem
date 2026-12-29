"""Piste Q : q-rationnels de Morier-Genoud--Ovsienko, developpements d'Ovsienko."""
import os, sys
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../C'))
import lib  # noqa

def qint_val(n, q):
    """[n]_q = (1-q^n)/(1-q) pour n entier (q valeur exacte)."""
    if n >= 0:
        return sum(q**i for i in range(n))
    return -q**n * qint_val(-n, q)

def qrat_val(x, q):
    """[x]_q evalue en q (Fraction), x Fraction, via [x+n]=q^n[x]+[n], [-1/x]=-1/(q[x])."""
    x = Fr(x)
    n = x.numerator // x.denominator
    y = x - n
    if y == 0:
        return qint_val(n, q)
    z = -1 / y  # z < -1
    return q**n * (-1 / (q * qrat_val(z, q))) + qint_val(n, q)

# --- series tronquees en h a l'ordre 2 (q = e^h) ---
class Ser:
    def __init__(s, a): s.a = [Fr(t) for t in a]
    def __add__(s, o): o = o if isinstance(o, Ser) else Ser([o, 0, 0]); return Ser([x+y for x, y in zip(s.a, o.a)])
    __radd__ = __add__
    def __neg__(s): return Ser([-x for x in s.a])
    def __sub__(s, o): return s + (-(o if isinstance(o, Ser) else Ser([o, 0, 0])))
    def __mul__(s, o):
        o = o if isinstance(o, Ser) else Ser([o, 0, 0]); a, b = s.a, o.a
        return Ser([a[0]*b[0], a[0]*b[1]+a[1]*b[0], a[0]*b[2]+a[1]*b[1]+a[2]*b[0]])
    __rmul__ = __mul__
    def inv(s):
        a0, a1, a2 = s.a; i0 = 1/a0
        return Ser([i0, -a1*i0**2, (a1**2 - a0*a2)*i0**3])
    def __truediv__(s, o): o = o if isinstance(o, Ser) else Ser([o, 0, 0]); return s * o.inv()
def qpow(n): return Ser([1, n, Fr(n*n, 2)])  # e^{nh}
def qint_ser(n):
    if n >= 0:
        r = Ser([0, 0, 0])
        for i in range(n): r = r + qpow(i)
        return r
    return -(qpow(n) * qint_ser(-n))
def qrat_ser(x):
    x = Fr(x); n = x.numerator // x.denominator; y = x - n
    if y == 0: return qint_ser(n)
    z = -1 / y
    return qpow(n) * (-(qpow(1) * qrat_ser(z)).inv()) + qint_ser(n)

def B1(t):
    t = Fr(t); f = t - (t.numerator // t.denominator)
    return Fr(0) if f == 0 else f - Fr(1, 2)
def B3b(t):
    t = Fr(t); f = t - (t.numerator // t.denominator)
    return f**3 - Fr(3, 2)*f**2 + Fr(1, 2)*f
def s3(a, b):
    """s3(a,b) = sum_{n=1}^{b-1} B1(n/b) B3(an/b) (Ovsienko eq. 6.6), en entiers."""
    tot = 0
    for n in range(1, b):
        r = (a*n) % b
        tot += (2*n - b) * (2*r**3 - 3*r*r*b + r*b*b)
    return Fr(tot, 4*b**4)
s3_direct = s3
def s3(a, b):
    """s3 via reciprocite (Ovsienko 6.9 / Apostol) : rapide."""
    r = a % b
    if r == 0: return Fr(0)
    return (Fr(-(r**4 - 5*r*r*b*b + b**4 + 3), 120) - b*r**3*s3(b, r)) / (r*b**3)

def OvsA(x):
    x = Fr(x); b = x.denominator
    return (x*x - x + 1 - Fr(1, b*b)) / 2
def OvsB(x):
    x = Fr(x); a, b = x.numerator, x.denominator
    return x**3/6 - x**2/4 + Fr(7, 12)*x - Fr(1, 4) + (1 - 2*x)/(4*b*b) - 10*s3(a, b)

def Ljet(Lp):
    """jet a l'ordre 2 en t (u=e^t) d'un polynome de Laurent lib.L : (p0,p1,p2)."""
    c = Lp.coeffs(); s = Lp.s
    p0 = sum(c); p1 = sum((i+s)*ci for i, ci in enumerate(c)); p2 = Fr(sum((i+s)**2*ci for i, ci in enumerate(c)), 2)
    return Ser([p0, p1, p2])
