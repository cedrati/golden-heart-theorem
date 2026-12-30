"""MU2 : limites radiales (numerique, float64 + extrapolation en t).
E~(tau) = sum sigma_{-3}(n) q^n (integrale d'Eichler de E4, a normalisation pres).
(a) niveau 1 : E~(x+it) - zeta(4)/(2 pi k^4 t) -> -zeta(3)/2 - (2 pi^3/3) i s3(h,k)   (x = h/k)
(b) F~(tau) = 196 E~(tau/14) - E~(14 tau) : aux x = z/Y admissibles, pas de pole, et
    Im lim F~(x+it) = -(2 pi^3/3) [196 S3(x/14) - S3(14x)],  donc  G(x) = -(1680/pi^3) Im lim F~ - 10 cub(x).
(c) contraste : en un x non admissible (ici 14 | Y), le pole ne se compense pas."""
import numpy as np
from fractions import Fraction as Fr
from mulib import S3, s3, G, cub
from math import pi, gcd
NMAX = 3_000_000
sig = np.zeros(NMAX+1)
for dd in range(1, NMAX+1):
    sig[dd::dd] += dd**-3.0
n = np.arange(NMAX+1, dtype=np.float64)
def Etil(x, t, scale=1.0):
    """sum sigma_{-3}(n) e(n*scale*(x+it)) , x en Fraction ; phase calculee exactement mod 1"""
    X = Fr(x)*Fr(scale).limit_denominator(10**6) if not isinstance(scale, Fr) else Fr(x)*scale
    p, q = X.numerator, X.denominator
    ph = (np.arange(NMAX+1, dtype=np.int64) % q) * (p % q) % q
    s = float(scale)
    w = np.exp(-2*pi*n*s*t)
    w[0] = 0
    return np.sum(sig*w*np.exp(2j*pi*ph/q))
def extrap(fun, ts=(4e-4, 3e-4, 2e-4, 1.5e-4)):
    ys = [fun(t) for t in ts]
    A = np.vander(np.array(ts), 3, increasing=True)   # c0 + c1 t + c2 t^2 (moindres carres)
    co = np.linalg.lstsq(A, np.array([y for y in ys]), rcond=None)[0]
    return co[0]
z3 = 1.2020569031595942; z4 = pi**4/90
print('(a) niveau 1')
for h, k in [(1, 5), (2, 7), (5, 17), (-41, 9)]:
    x = Fr(h, k)
    c0 = extrap(lambda t: Etil(x, t, Fr(1)) - z4/(2*pi*k**4*t))
    pred = complex(-z3/2, -(2*pi**3/3)*float(s3(h, k)))
    print('   x =', x, ' lim =', c0, ' predit =', pred, ' ecart', abs(c0-pred))
print('(b) F~ aux points admissibles (z, Y premiers entre eux, premiers a 14)')
for z, Y in [(-41, 9), (1, 3), (5, 11), (-3, 13), (19, 5)]:
    x = Fr(z, Y)
    F = lambda t: 196*Etil(x, t/14, Fr(1, 14)) - Etil(x, 14*t, Fr(14))
    # attention : E~(tau/14) en tau = x+it : n*(x+it)/14 ; on passe scale=1/14 et t (la fonction multiplie par scale)
    F = lambda t: 196*Etil(x, t, Fr(1, 14)) - Etil(x, t, Fr(14))
    raw = [F(t) for t in (4e-4, 2e-4)]
    c0 = extrap(F)
    pred_im = -(2*pi**3/3)*float(196*S3(x/14) - S3(14*x))
    Gnum = -(1680/pi**3)*c0.imag - 10*float(cub(x))
    print('   x = %s : F~(x+i t) t=4e-4,2e-4 : %s ; lim Im = %.9f predit %.9f ; G num = %.6f, G exact = %s = %.6f ; Re lim = %.6f (195*(-zeta3/2) = %.6f)'
          % (x, [complex(round(v.real, 4), round(v.imag, 4)) for v in raw], c0.imag, pred_im, Gnum, G(x), float(G(x)), c0.real, -195*z3/2))
print('(c) contraste : x non admissible')
for z, Y in [(1, 14), (2, 7)]:
    x = Fr(z, Y)
    F = lambda t: 196*Etil(x, t, Fr(1, 14)) - Etil(x, t, Fr(14))
    print('   x = %s : t*F~(x+it) pour t = 4e-4, 2e-4, 1e-4 :' % x, [complex(round((t*F(t)).real, 6), round((t*F(t)).imag, 6)) for t in (4e-4, 2e-4, 1e-4)])
