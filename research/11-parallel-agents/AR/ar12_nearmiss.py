"""AR12 : quasi-zeros de l'orbite (|d2| = 1680) de la boite ar3 (Y <= 3000, |x| <= 30) : n = |det(Ef, f)|/28,
fraction continue, prefixe commun avec les points fixes xi1, xi2 de E, et presence dans la liste S2 (n <= 10^11,
n = 0, +-1 mod 5 seulement)."""
import json
from arlib import *
w, V, Q = CLASSES['twins']; cl = MF.setup(w); E = cl['E']
XI1 = [-8, 1, 3, 8, 1, 4, 2, 2, 2, 1, 7, 1, 4, 2, 2, 2, 1, 7]; XI2 = [-8, 1, 6, 2, 2, 4, 1, 7, 1, 2, 2, 2, 4, 1, 7, 1, 2, 2]
S2 = {}
for l in open('../S2/small_1-9-11-2-2_100000000000.txt'):
    n, Yt, d = map(int, l.split()); S2.setdefault(n, []).append(d)
pts = json.load(open('ar3_twins_3000_30.json'))
print('xi1 = [%s ...], xi2 = [%s ...]' % (','.join(map(str, XI1)), ','.join(map(str, XI2))))
for v, z, Y in pts:
    if abs(v) != 1680: continue
    f = f_of_zY(V, z, Y); n = abs(MF.det(MF.app(E, f), f))//28
    fc = cf(z, Y)
    def pre(xi):
        k = 0
        while k < len(fc) and k < len(xi) and fc[k] == xi[k]: k += 1
        return k
    k1, k2 = pre(XI1), pre(XI2)
    side, k = ('xi1', k1) if k1 >= k2 else ('xi2', k2)
    print('d2=%6d x=%d/%d n=%d (mod 5 : %d) FC=%s ; prefixe commun avec %s : %d termes ; dans S2 : %s'
          % (v, z, Y, n, n % 5, fc, side, k, S2.get(n)))
