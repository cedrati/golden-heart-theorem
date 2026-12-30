"""GAP2 : enumeration COMPLETE des E-orbites de points admissibles (z,Y) avec |n(z,Y)| <= N, pour une classe,
toutes orbites t = zY mod 7, SANS filtre mod 5 (contrairement a S2).  Un representant par orbite {+-E^j f} :
domaine 1/lam <= |L1/L2| < lam (L_i = z - xi_i Y, lam = |valeur propre| de E ; E multiplie |L1/L2| par lam^2),
Y > 0.  d2 flottant (BHK vectorise) comme filtre |d2| < thr + marge, puis confirmation exacte (Fraction, BHK).
Convention de signe : s = d2 * signe(n) est E-invariant (d2(Ef) = -d2(f), n(Ef) = -n(f), verifie).
usage : gap2_enum.py classe N thr  -> gap2_<classe>_<N>.json  (liste (z, Y, n, d2) avec |d2| <= thr)"""
import sys, json, math, time
import numpy as np
from gaplib import *
name = sys.argv[1]; NMAX = int(float(sys.argv[2])); thr = int(sys.argv[3])
I = info(name); A, B, C = (int(x) for x in I['N']); Q = I['Q']; D = B*B - 4*A*C
r = sorted([(-B - math.sqrt(D))/(2*A), (-B + math.sqrt(D))/(2*A)]); xi1, xi2 = r
tr = abs(I['E'][0] + I['E'][3]); lam = (tr + math.sqrt(tr*tr + 4))/2   # det E = -1
delta = xi2 - xi1; R2 = math.sqrt(lam*NMAX/abs(A))
Ymax = int(2*R2/delta) + 2
t0 = time.time(); out = []; tot = {1: 0, 2: 0, 3: 0}; MARGIN = 20000.0
def zint(Y):
    """intervalles de z ou |n(z,Y)| <= NMAX (flottant, elargis de 1)"""
    ivs = []
    b = B*Y; c = C*Y*Y
    def roots(rhs):  # A z^2 + b z + c - rhs = 0
        disc = b*b - 4*A*(c - rhs)
        if disc < 0: return None
        s = math.sqrt(disc); u, v = (-b - s)/(2*A), (-b + s)/(2*A)
        return (min(u, v), max(u, v))
    sA = 1 if A > 0 else -1
    big = roots(sA*NMAX); small = roots(-sA*NMAX)   # {sA*q <= N} = big ; {sA*q < -N} = small (interieur)
    if big is None: return []
    if small is None: return [(math.floor(big[0]) - 1, math.ceil(big[1]) + 1)]
    return [(math.floor(big[0]) - 1, math.ceil(small[0]) + 1), (math.floor(small[1]) - 1, math.ceil(big[1]) + 1)]
CH = 4000
for Y0 in range(1, Ymax + 1, CH):
    zs = []; Ys = []
    for Y in range(Y0, min(Y0 + CH, Ymax + 1)):
        if Y % 2 == 0 or Y % 7 == 0: continue
        for a, b in zint(Y):
            if b < a: continue
            z = np.arange(a, b + 1, dtype=np.int64); zs.append(z); Ys.append(np.full(len(z), Y, dtype=np.int64))
    if not zs: continue
    z = np.concatenate(zs); Yv = np.concatenate(Ys)
    m = (z % 2 != 0) & (z % 7 != 0) & (np.gcd(z, Yv) == 1)
    z = z[m]; Yv = Yv[m]
    zf = z.astype(float); Yf = Yv.astype(float)
    n = A*z*z + B*z*Yv + C*Yv*Yv          # int64 exact (|.| << 9e18 dans nos bornes)
    L1 = zf - xi1*Yf; L2 = zf - xi2*Yf
    with np.errstate(divide='ignore'):
        rho = np.abs(L1/L2)
    m = (np.abs(n) <= NMAX) & (rho >= 1/lam) & (rho < lam)
    z = z[m]; Yv = Yv[m]; n = n[m]
    t = (z*Yv) % 7; t = np.minimum(t, 7 - t)
    for k in (1, 2, 3): tot[k] += int((t == k).sum())
    d = d2_vec(Q, z, Yv)
    for i in np.nonzero(np.abs(d) < thr + MARGIN + 5e-8*Yf[m]**2)[0]:
        zz, YY = int(z[i]), int(Yv[i]); v = d2_bhk(Q, zz, YY); assert v.denominator == 1
        if abs(v) <= thr: out.append((zz, YY, int(n[i]), int(v)))
print('classe %s : |n| <= %d, Ymax %d, orbites (t=1,2,3) %s, %d avec |d2| <= %d, %.0f s'
      % (name, NMAX, Ymax, tot, len(out), thr, time.time() - t0))
json.dump(dict(cls=name, N=NMAX, thr=thr, tot=tot, pts=out), open('gap2_%s_%d.json' % (name, NMAX), 'w'))
