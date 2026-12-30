"""GAP8 : les orbites de niveau |k| = 1 (|d2| = 1680) de l'orbite t=+-2 des jumelles, n <= N (gap2_twins_N.json).
Pour chaque E-orbite : representant de plus petit Y (parmi E^j f, |j| <= 6), fraction continue de x = z/Y,
plus long prefixe commun avec xi1 / xi2, et rapports successifs des n."""
import json, sys
from fractions import Fraction as Fr
from gaplib import *
N = sys.argv[1] if len(sys.argv) > 1 else '1000000000'
I = info('twins'); Ez = tuple(int(x) for x in I['EzY']); Q = I['Q']
a, b, c, d = Ez; Ei = (d*-1, b, c, -a*1)  # inverse de E (det -1) : E^-1 = -(d,-b,-c,a)
Ei = (-d, b, c, -a)
XI1 = [-8, 1, 3, 8, 1, 4] + [2, 2, 2, 1, 7, 1, 4]*6; XI2 = [-8, 1, 6, 2, 2, 4] + [1, 7, 1, 2, 2, 2, 4]*6
def app(g, v): return (g[0]*v[0] + g[1]*v[1], g[2]*v[0] + g[3]*v[1])
def norm(v): return v if v[1] > 0 else (-v[0], -v[1])
def minY(z, Y):
    best = (Y, z); v = (z, Y); w = (z, Y)
    for j in range(6):
        v = norm(app(Ez, v)); w = norm(app(Ei, w))
        for u in (v, w):
            if u[1] > 0 and u[1] < best[0]: best = (u[1], u[0])
    return best[1], best[0]
def pre(f, xi):
    k = 0
    while k < len(f) and f[k] == xi[k]: k += 1
    return k
def main():
    J = json.load(open('gap2_twins_%s.json' % N))
    pts = [(abs(n), d*(1 if n > 0 else -1), z, Y) for z, Y, n, d in J['pts'] if abs(d) == 1680]
    pts.sort()
    prev = None
    for n, s, z, Y in pts:
        z2, Y2 = minY(z, Y)
        assert abs(d2_bhk(Q, z2, Y2)) == 1680
        f = cf(z2, Y2); k1, k2 = pre(f, XI1), pre(f, XI2)
        side, k = ('xi1', k1) if k1 >= k2 else ('xi2', k2)
        print('s=%+d n=%12d (n mod 16 = %2d) x=%d/%d FC=%s ; prefixe %s : %d ; reste %s%s' %
              (s//1680, n, n % 16, z2, Y2, f, side, k, f[k:], '' if prev is None else ' ; n/n_prec=%.1f' % (n/prev)))
        prev = n

if __name__ == '__main__':
    main()
