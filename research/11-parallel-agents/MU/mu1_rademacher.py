"""MU1 : (a) s3 rapide = s3 direct ; (b) formule de Rademacher (poids -2) pour S3, exacte ;
(c) d2 = Y^2 G(z/Y) (contre mflib.d2 de MF, avec le signe) ; (d) periode r_gamma de G sous
Gamma_0^0(14) = V Gamma' V^-1 (coord. (z,Y)) : polynome de degre <= 2 en x, = formule explicite,
= C~ de MF :  Y^2 r_g(z/Y) = C~_{g'}(f), g' = V^-1 diag(14,1)^-1 ... (via conjugaison) ; (e) f1."""
import random
from fractions import Fraction as Fr
from math import gcd
from mulib import *
import mflib as MF
random.seed(11)
def egcd_mat(c, d):
    # (a,b) avec a d - b c = 1
    def eg(x, y):
        if y == 0: return (x, 1, 0)
        g_, u, w = eg(y, x % y); return (g_, w, u-(x//y)*w)
    g_, u, w = eg(d, c)      # d u + c w = g_
    if g_ < 0: u, w = -u, -w
    return (u, -w)           # a = u, b = -w : a d - b c = u d + w c = 1
# (a)
bad = 0
for _ in range(400):
    k = random.randint(1, 300); h = random.randint(-1000, 1000)
    if gcd(h, k) != 1: continue
    bad += s3(h, k) != s3_direct(h, k)
print('(a) s3 par reciprocite = s3 direct : echecs', bad)
# (b)
bad = n = 0
for _ in range(600):
    c = random.randint(1, 60); d = random.randint(-200, 200)
    if gcd(c, d) != 1: continue
    a, b = egcd_mat(c, d); a += c*random.randint(-3, 3); b = (a*d-1)//c
    assert a*d-b*c == 1
    k = random.randint(1, 80); h = random.randint(-300, 300)
    if gcd(h, k) != 1: continue
    x = Fr(h, k); U = c*x + d
    if U == 0: continue
    lhs = U*U*S3((a*x+b)/U) - S3(x)
    rhs = Rad((a, b, c, d), x) + Fr(c, 40)/(k**4*U)
    n += 1; bad += lhs != rhs
print('(b) Rademacher poids -2 pour S3 : echecs', bad, '/', n)
# (c)
cl = MF.setup((1, 9, 11, 2, 2))
adm = []
for N in range(1, 300):
    for e in range(-3*N, 3*N):
        if gcd(e, N) == 1 and MF.admissible(cl, (e, N)) and MF.app(cl['A'], (e, N))[1] != 0: adm.append((e, N))
bad = sgn = 0; S = random.sample(adm, 500)
for f in S:
    z, Y = zY(f); val = Y*Y*G(Fr(z, Y)); ref = MF.d2(cl, f)
    bad += abs(val) != abs(ref); sgn += val == ref
print('(c) |d2| = |Y^2 G(z/Y)| : echecs', bad, '/ 500 ; meme signe que mflib.d2 :', sgn, '/ 500')
# (d) periode
Vm = V; Vi = (2, 127, -5, -317)
def to_fcoords(g):
    """g agit sur (z,Y) ; delta = (a,14b'... ) : y = (14z, Y) -> delta = (a, 14 b; c/14, d) sur y ; gamma' = V^-1 delta V"""
    a, b, c, d = g
    delta = (a, 14*b, c//14, d)
    return MF.mul(Vi, MF.mul(delta, Vm))
bad1 = bad2 = bad3 = n = 0
for _ in range(150):
    while True:
        c = 14*random.randint(-6, 6); d = random.randint(-300, 300)
        if gcd(c, d) == 1 and d % 14: 
            a, b = egcd_mat(c, d) if c else (d, 0)
            # ajuster a pour 14 | b : b = (a d - 1)/c ; a -> a + t c ne change pas b mod 14 ... on resout a d ≡ 1 mod 14c
            if c:
                a = pow(d, -1, abs(14*c)); b = (a*d-1)//c
                if b % 14 == 0: break
            else:
                if d in (1, -1): a, b = d, 14*random.randint(-5, 5); break
    g = (a, b, c, d); assert a*d-b*c == 1 and b % 14 == 0 and c % 14 == 0
    gp = to_fcoords(g); assert MF.inGammaR(cl, gp)
    fs = random.sample(adm, 8)
    pts = []
    for f in fs:
        z, Y = zY(f); x = Fr(z, Y)
        if c*x + d == 0: continue
        gx = (a*x+b)/(c*x+d)
        lhs = (c*x+d)**2*G(gx) - G(x)
        r = r_gamma(g, x)
        bad1 += lhs != r
        # C~ de MF
        if MF.app(cl['A'], MF.app(gp, f))[1] != 0:
            bad3 += Y*Y*r != MF.ev(MF.Ctilde(cl, gp), f)
        pts.append((x, r))
    # degre <= 2 : interpolation sur 3 points, test des autres
    (x1, r1), (x2, r2), (x3, r3) = pts[:3]
    def lag(x):
        return (r1*(x-x2)*(x-x3)/((x1-x2)*(x1-x3)) + r2*(x-x1)*(x-x3)/((x2-x1)*(x2-x3)) + r3*(x-x1)*(x-x2)/((x3-x1)*(x3-x2)))
    bad2 += sum(1 for x, r in pts[3:] if lag(x) != r)
    n += 1
print('(d) gammas testes', n, ': (cx+d)^2 G(gx) - G(x) = r_g(x) formule explicite : echecs', bad1,
      '; r_g quadratique en x : echecs', bad2, '; Y^2 r_g = C~_{g\'}(f) de MF : echecs', bad3)
# (e) f1
f1 = (-5, 17); z1, Y1 = zY(f1); x1 = Fr(z1, Y1)
print('(e) f1 =', f1, ' (z,Y) =', (z1, Y1), ' zY mod 7 =', (z1*Y1) % 7, ' G(x1) =', G(x1), ' Y^2 G =', Y1*Y1*G(x1), ' mflib d2 =', MF.d2(cl, f1))
# decomposition du terme constant de G(x1)
print('    196 s3(z1,14Y1) =', 196*s3(z1, 14*Y1), ' s3(14z1,Y1) =', s3(14*z1, Y1), ' -10 cub(x1) =', -10*cub(x1))
