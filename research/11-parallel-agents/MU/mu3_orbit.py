"""MU3 : l'orbite de f1 parcourue par gamma dans Gamma_0^0(14) (coord. (z,Y)), d2(gamma f1) = -1680 + 81 r_gamma(x1).
(a) t22 rapide (via Rademacher en x=0) = t22 direct ; (b) balayage : c = 14c', 1<=c'<=CMAX, |d|<=DMAX, 3 relevements de a ;
    d2 = Y'^2 G(gamma x1) ; controle d2 = -1680 + 81 r_gamma(x1) sur un sous-echantillon ;
(c) divisibilite par 1680, min |d2|, histogramme des petits niveaux k = d2/1680 ;
(d) decomposition 81*r = T_a + T_t + T_d + T_pol (s3(a,.), t22(d,.), s3(d,.), polynome) : taille relative ;
(e) motifs de signe testes."""
import random, sys, time
from fractions import Fraction as Fr
from math import gcd
from collections import Counter
from mulib import *
CMAX, DMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 30, int(sys.argv[2]) if len(sys.argv) > 2 else 1500
def t22_fast(d, c):
    """t22(d,c) depuis la formule de Rademacher au point x = 0 (U = d, gamma 0 = b/d), d != 0"""
    if c == 1: return Fr(1, 36)
    a = pow(d, -1, c); b = (a*d-1)//c
    rhs = Fr(d**3, 120*c**3) + s3(a, c)*d*d + s3(d, c) + Fr(1, 120*c**3*d) + Fr(c, 40*d) - d*d*S3(Fr(b, d))
    return rhs*Fr(2, 3*d)
random.seed(3); bad = 0
for _ in range(300):
    c = random.randint(1, 120); d = random.randint(-500, 500)
    if d == 0 or gcd(c, d) != 1: continue
    bad += t22_fast(d, c) != t22(d, c)
print('(a) t22 rapide = t22 direct : echecs', bad)
x1 = Fr(-41, 9); G1 = G(x1); assert 81*G1 == -1680
def parts(g, x):
    a, b, c, d = g
    if c < 0: a, b, c, d = -a, -b, -c, -d
    U = c*x + d; c1, c2 = 14*c, c//14
    Ta = 1120*U*U*(196*s3(a, c1) - s3(a, c2))
    Tt = -1680*U*(196*t22_fast(d, c1) - t22_fast(d, c2))
    Td = 1120*(196*s3(d, c1) - s3(d, c2))
    return Ta, Tt, Td
t0 = time.time()
lev = Counter(); n = 0; notdiv = 0; mins = None; ex1680 = []; ratios = []; chk = 0; chkbad = 0
sgn_stats = Counter()
for cp in range(1, CMAX+1):
    c = 14*cp
    for d in range(-DMAX, DMAX+1):
        if gcd(d, 14*c) != 1: continue
        a0 = pow(d, -1, 14*c)
        for j in (-1, 0, 1):
            a = a0 + 14*c*j; b = (a*d-1)//c
            assert b % 14 == 0
            g = (a, b, c, d)
            U = c*x1 + d
            Yp = 9*U                       # Y' = c z1 + d Y1
            xp = (a*x1+b)/U
            d2v = Yp*Yp*G(xp)
            assert d2v.denominator == 1
            d2v = int(d2v); n += 1
            if d2v % 1680: notdiv += 1
            k = d2v // 1680; lev[k] += 1
            if abs(d2v) == 1680 and len(ex1680) < 12: ex1680.append((g, xp))
            if n % 50 == 1:
                chk += 1
                r = r_gamma(g, x1); chkbad += (-1680 + 81*r != d2v)
                Ta, Tt, Td = parts(g, x1); Ta, Tt, Td = 81*Ta, 81*Tt, 81*Td
                Tp = d2v + 1680 - Ta - Tt - Td
                M = max(abs(Ta), abs(Tt), abs(Td), abs(Tp))
                ratios.append(float(abs(d2v))/float(M))
                sgn_stats['sign d2 = sign Ta'] += (d2v > 0) == (Ta > 0)
                sgn_stats['sign d2 = sign(Ta+Tt+Td)'] += (d2v > 0) == (Ta+Tt+Td > 0)
                sgn_stats['sign d2 = sign Tp'] += (d2v > 0) == (Tp > 0)
                sgn_stats['total'] += 1
            sgn_stats['sign d2 = -sign(z\')'] += (d2v > 0) == ((a*(-41)+b*9) < 0)
            sgn_stats['sign d2 = sign(U)'] += (d2v > 0) == (U > 0)
            sgn_stats['d2 < 0'] += d2v < 0
print('(b) gammas : %d (CMAX=%d, DMAX=%d), %.0f s ; controle -1680 + 81 r_g(x1) = d2 : %d echecs / %d' % (n, CMAX, DMAX, time.time()-t0, chkbad, chk))
print('(c) d2 non divisible par 1680 :', notdiv, '; d2 = 0 :', lev[0], '; min |d2| =', 1680*min(abs(k) for k in lev))
print('    niveaux k = d2/1680, |k| <= 12 :', sorted((k, v) for k, v in lev.items() if abs(k) <= 12))
print('    exemples |d2| = 1680 :', [(g, str(xp)) for g, xp in ex1680[:6]])
rs = sorted(ratios)
print('(d) |d2| / max(|T_a|,|T_t|,|T_d|,|T_pol|) sur %d gammas : min %.2e, mediane %.2e, max %.2e' % (len(rs), rs[0], rs[len(rs)//2], rs[-1]))
print('(e) motifs de signe (fraction des cas) :', {k: round(v/(sgn_stats['total'] if k.startswith('sign d2 = sign T') or '(Ta' in k else n), 3) for k, v in sgn_stats.items() if k != 'total'})
