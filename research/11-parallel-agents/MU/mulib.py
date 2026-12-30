"""Agent MU : sommes de Dedekind-Apostol s3, formule de type Rademacher pour leur transformation
(poids -2), fonction G(x) telle que d2 = Y^2 G(z/Y) (jumelles, V de B), periode r_gamma de G
sous Gamma_0^0(14).  Tout exact (Fraction).  Conventions :
  S3(x) = s3(h,k) = sum_{j=1}^{k-1} (j/k) B3bar(h j/k)  pour x = h/k reduit, k > 0 ;
  t22(d,c) = sum_{j mod c} B2bar(j/c) B2bar(d j/c).
"""
import os, sys
from fractions import Fraction as Fr
from math import gcd
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'MF'))

def B3(x): return x**3 - Fr(3, 2)*x**2 + x/2
def B2(x): return x*x - x + Fr(1, 6)

def s3_direct(h, k):
    h %= k
    return sum(Fr(j, k)*B3(Fr((h*j) % k, k)) for j in range(1, k))

def s3(h, k):
    """s3(h,k) par la reciprocite d'Apostol (rapide) ; k>0, gcd(h,k)=1.
    s3(-h,k) = -s3(h,k) ; s3(h+k,k)=s3(h,k) ;
    h k^3 s3(h,k) + k h^3 s3(k,h) = -(h^4 + k^4 - 5 h^2 k^2 + 3)/120   (h,k>0)"""
    assert k > 0
    h %= k
    if h == 0: return Fr(0)          # k = 1
    if 2*h > k: return -s3(k - h, k)
    return (Fr(-(h**4 + k**4 - 5*h*h*k*k + 3), 120) - k*h**3*s3(k, h)) / (h*k**3)

def t22(d, c):
    return sum(B2(Fr(j, c))*B2(Fr((d*j) % c, c)) for j in range(c))

def S3(x):
    x = Fr(x); return s3(x.numerator, x.denominator)

def Rad(g, x):
    """R_g(x) (c>0) : (cx+d)^2 S3(gx) - S3(x) = R_g(x) + c/(40 k^4 (cx+d)),  k = denominateur de x.
    R_g(x) = U^3/(120 c^3) + s3(a,c) U^2 - (3/2) t22(d,c) U + s3(d,c) + 1/(120 c^3 U),  U = cx+d."""
    a, b, c, d = g; assert c > 0
    U = c*x + d
    return U**3/Fr(120*c**3) + s3(a, c)*U*U - Fr(3, 2)*t22(d, c)*U + s3(d, c) + Fr(1, 120*c**3)/U

# ---- jumelles : d2 = Y^2 G(x), x = z/Y, V f = (14 z, Y), V de B ----
V = (-317, -127, 5, 2)
def cub(x): return 2561*x**3 + 30786*x**2 + 123355*x + 165186
def G(x):
    x = Fr(x)
    return 1120*(196*S3(x/14) - S3(14*x)) - 10*cub(x)
def zY(f):
    y1, Y = V[0]*f[0] + V[1]*f[1], V[2]*f[0] + V[3]*f[1]
    assert y1 % 14 == 0
    return y1//14, Y

def r_gamma(g, x):
    """periode de G pour g = (a,b;c,d) dans Gamma_0^0(14) (14|b, 14|c) : (cx+d)^2 G(gx) - G(x),
    par la formule de Rademacher appliquee a g1 = (a,b/14;14c,d) sur x/14 et g2 = (a,14b;c/14,d) sur 14x."""
    a, b, c, d = g
    assert b % 14 == 0 and c % 14 == 0 and a*d - b*c == 1
    x = Fr(x)
    if c < 0: a, b, c, d = -a, -b, -c, -d
    U = c*x + d
    ycub = (2561*(a*x+b)**3 + 30786*(a*x+b)**2*U + 123355*(a*x+b)*U**2 + 165186*U**3)/U
    pol = -10*(ycub - cub(x))
    if c == 0: return pol
    R1 = Rad((a, b//14, 14*c, d), x/14)
    R2 = Rad((a, 14*b, c//14, d), 14*x)
    return 1120*(196*R1 - R2) + pol
