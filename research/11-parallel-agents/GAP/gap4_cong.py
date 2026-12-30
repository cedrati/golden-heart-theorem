"""GAP4 : congruences de s = d2*signe(n)/1680 sur l'orbite t = +-2 des jumelles (et t = +-1 du temoin, controle).
(a) TOUTE l'orbite, |n| <= 10^7 (d2 exact, Fraction) : residus atteints mod M ;
(b) les niveaux observes (S2, n <= 1e11, |d2| < 480000) : residus atteints ;
(c) loi eventuelle s mod M = fonction de (n mod M') : test."""
import sys, json, math
import numpy as np
from collections import Counter, defaultdict
from gaplib import *
MODS = [2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 17, 19, 23, 25, 27, 32, 49]
def orbit_points(name, N, tt):
    I = info(name); A, B, C = (int(x) for x in I['N']); Q = I['Q']; D = B*B - 4*A*C
    xi1, xi2 = sorted([(-B - math.sqrt(D))/(2*A), (-B + math.sqrt(D))/(2*A)])
    tr = abs(I['E'][0] + I['E'][3]); lam = (tr + math.sqrt(tr*tr + 4))/2
    R2 = math.sqrt(lam*N/abs(A)); Ymax = int(2*R2/(xi2 - xi1)) + 2
    out = []
    for Y in range(1, Ymax + 1):
        if Y % 2 == 0 or Y % 7 == 0: continue
        lo = int(min(xi1, xi2)*Y - R2) - 2; hi = int(max(xi1, xi2)*Y + R2) + 2
        z = np.arange(lo, hi + 1, dtype=np.int64)
        n = A*z*z + B*z*Y + C*Y*Y
        L1 = z - xi1*Y; L2 = z - xi2*Y
        with np.errstate(divide='ignore'): rho = np.abs(L1/L2)
        t = (z*Y) % 7; t = np.minimum(t, 7 - t)
        m = (np.abs(n) <= N) & (rho >= 1/lam) & (rho < lam) & (z % 2 != 0) & (z % 7 != 0) & (np.gcd(z, Y) == 1) & (t == tt)
        for zz, nn in zip(z[m], n[m]): out.append((int(zz), Y, int(nn)))
    return I, out
def main():
  res = {}
  for name, tt in (('twins', 2), ('witness', 1)):
      I, pts = orbit_points(name, 10**7, tt)
      S = []
      for z, Y, n in pts:
          d = d2_bhk(I['Q'], z, Y); assert d.denominator == 1 and int(d) % 1680 == 0
          S.append((abs(n), int(d)*(1 if n > 0 else -1)//1680))
      res[name] = S
      print('== %s orbite t=+-%d, |n| <= 1e7 : %d points, tous d2 = 0 mod 1680 (exact) ; zeros : %d' % (name, tt, len(S), sum(1 for n, s in S if s == 0)))
      for M in MODS:
          c = Counter(s % M for n, s in S)
          print('  mod %2d : residus atteints %d/%d, 0 atteint : %s, min/max effectif %d/%d' % (M, len(c), M, 'oui' if c[0] else 'NON', min(c.values()), max(c.values())))
      # loi s mod M fonction de n mod M' ?
      laws = []
      for M in (2, 3, 4, 5, 8, 9, 16):
          for Mp in (2, 3, 4, 5, 7, 8, 9, 16, 32, 5*16, 7*16, 3*16):
              f = defaultdict(set)
              for n, s in S: f[n % Mp].add(s % M)
              if all(len(v) == 1 for v in f.values()):
                  laws.append((M, Mp, dict(sorted((k, min(v)) for k, v in f.items()))))
      print('  lois "s mod M = f(n mod M\')" exactes sur ces points :')
      for M, Mp, f in laws:
          z_ok = [r for r, v in f.items() if v == 0]
          print('    M=%d, M\'=%d : %s ; classes de n permettant s = 0 mod M : %s' % (M, Mp, f, z_ok))
  # (b) niveaux S2
  lev = Counter()
  for l in open('../S2/small_1-9-11-2-2_100000000000.txt'):
      n, Y, d = map(int, l.split())
      if n % 7 in (2, 5): lev[d//1680] += 1
  print('== niveaux S2 (jumelles, n <= 1e11, |s| < 286) : %d niveaux signes distincts' % len(lev))
  for M in MODS:
      c = Counter(s % M for s in lev)
      print('  mod %2d : residus des niveaux %s ; 0 : %s' % (M, sorted(c), 'oui' if c[0] else 'NON'))

if __name__ == '__main__':
    main()