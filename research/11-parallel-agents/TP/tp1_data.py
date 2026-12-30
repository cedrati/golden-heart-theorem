"""TP1 : donnees.  Toute l'orbite (un representant par E-orbite, domaine de GAP2) pour |n| <= N,
d2 flottant (BHK vectorise, erreur <~ 1e-8 Y^2), et la phase theta = log|L1/L2| / (2 log lam) dans [-1/2, 1/2)
(E decale theta de 1 : theta mod 1 est une coordonnee E-invariante de l'orbite).
usage : tp1_data.py N  -> tp1_<classe>_t<t>_<N>.npz"""
import os, sys, math, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'GAP'))
from gaplib import info, d2_vec
CASES = [('twins', 2), ('witness', 1), ('c1835', 1), ('cousin', 2), ('twins', 1), ('twins', 3)]

def orbit(name, N, tt):
    I = info(name); A, B, C = (int(x) for x in I['N']); Q = I['Q']; D = B*B - 4*A*C
    xi1, xi2 = sorted([(-B - math.sqrt(D))/(2*A), (-B + math.sqrt(D))/(2*A)])
    tr = abs(I['E'][0] + I['E'][3]); lam = (tr + math.sqrt(tr*tr + 4))/2
    R2 = math.sqrt(lam*N/abs(A)); Ymax = int(2*R2/(xi2 - xi1)) + 2
    Zs, Ys = [], []
    for Y in range(1, Ymax + 1):
        if Y % 2 == 0 or Y % 7 == 0: continue
        lo = int(min(xi1, xi2)*Y - R2) - 2; hi = int(max(xi1, xi2)*Y + R2) + 2
        z = np.arange(lo, hi + 1, dtype=np.int64)
        n = A*z*z + B*z*Y + C*Y*Y
        L1 = z - xi1*Y; L2 = z - xi2*Y
        with np.errstate(divide='ignore'): rho = np.abs(L1/L2)
        t = (z*Y) % 7; t = np.minimum(t, 7 - t)
        m = (np.abs(n) <= N) & (rho >= 1/lam) & (rho < lam) & (z % 2 != 0) & (z % 7 != 0) & (np.gcd(z, Y) == 1) & (t == tt)
        Zs.append(z[m]); Ys.append(np.full(m.sum(), Y, dtype=np.int64))
    z = np.concatenate(Zs); Y = np.concatenate(Ys)
    n = A*z*z + B*z*Y + C*Y*Y
    d = d2_vec(Q, z, Y)
    zf, Yf = z.astype(float), Y.astype(float)
    theta = np.log(np.abs((zf - xi1*Yf)/(zf - xi2*Yf)))/(2*math.log(lam))
    return dict(z=z, Y=Y, n=n, d2=d, theta=theta, lam=lam)

if __name__ == '__main__':
    N = int(float(sys.argv[1]))
    for name, tt in CASES:
        t0 = time.time(); D = orbit(name, N, tt)
        np.savez(os.path.join(HERE, 'tp1_%s_t%d_%d.npz' % (name, tt, N)), **D)
        print('%-8s t=+-%d : %7d points, |n| <= %g, max Y %d, %.0f s' % (name, tt, len(D['z']), N, D['Y'].max(), time.time() - t0))
