"""GAP13 : sur les familles a un parametre de AR (x = [w; t, tail], d2 = polynome exact de degre <= 3 en t sur t = t0 mod 14,
AR5 demontre), on determine EXACTEMENT, pour tout t >= 1 du bon residu (sans borne), toutes les valeurs |d2| <= X = 40*1680.
Methode (rigoureuse a l'arrondi pres des racines, marge +-3 pas) : {t : |p(t)| <= X} est contenu dans la reunion des intervalles
entre racines reelles de p - X et p + X ; on teste exactement chaque t du residu dans ces intervalles elargis.
usage : gap13_fam.py classe a0 B Lmax lo hi [orbite t]"""
import sys, itertools, json
import numpy as np
sys.path.insert(0, '../AR')
from ar5lib import *
from collections import Counter
name = sys.argv[1]; a0 = int(sys.argv[2]); B = int(sys.argv[3]); Lmax = int(sys.argv[4]); lo, hi = float(sys.argv[5]), float(sys.argv[6])
torb = int(sys.argv[7]) if len(sys.argv) > 7 else None
w0, V, Q = CLASSES[name]
orbit = {torb, 7 - torb} if torb else None
X = 40*1680
tails = [[]] + [[s] for s in range(1, B + 1)] + [[s, u] for s in range(1, 5) for u in range(1, 5)]
def val(w):
    a, b, c, d = Mw(w); return a/c if c else float('inf')
vals = Counter(); pts = {}; nfam = npol = 0; nnul = 0; big = 0
for L in range(1, Lmax + 1):
    for rest in itertools.product(range(1, B + 1), repeat=L - 1):
        w = [a0] + list(rest)
        if not (lo - 0.3 <= val(w) <= hi + 0.3): continue
        for tail in tails:
            nfam += 1
            for t0, c, zs in fam(Q, w, tail, orbit=orbit):
                npol += 1
                if zs == 'IDENTIQUEMENT NUL': nnul += 1; continue
                cc = [float(x) for x in c]
                cand = set()
                for s in (X, -X, 0):
                    q = [cc[0] - s] + cc[1:]
                    while len(q) > 1 and q[-1] == 0: q.pop()
                    if len(q) <= 1: continue
                    rr = sorted(r.real for r in np.roots(q[::-1]) if abs(r.imag) < 1e-6*max(1, abs(r)))
                    for r in rr:
                        k = (r - t0)/14
                        for kk in range(int(np.floor(k)) - 3, int(np.ceil(k)) + 4):
                            if kk >= 0: cand.add(t0 + 14*kk)
                # intervalles entiers entre racines : si p est petit sur un long intervalle, on le parcourt
                allr = []
                for s in (X, -X):
                    q = [cc[0] - s] + cc[1:]
                    while len(q) > 1 and q[-1] == 0: q.pop()
                    if len(q) > 1: allr += [r.real for r in np.roots(q[::-1]) if abs(r.imag) < 1e-6*max(1, abs(r))]
                allr = sorted(allr)
                for a, b in zip(allr, allr[1:]):
                    m = (a + b)/2
                    if abs(np.polyval(cc[::-1], m)) <= X:
                        ka, kb = int(np.floor((a - t0)/14)) - 1, int(np.ceil((b - t0)/14)) + 1
                        if kb - ka > 10**6: big += 1; continue
                        for kk in range(max(ka, 0), kb + 1): cand.add(t0 + 14*kk)
                for k in range(0, 4): cand.add(t0 + 14*k)
                for t in cand:
                    v = int(peval(c, t))
                    if abs(v) <= X:
                        p = point(w, t, tail); vals[abs(v)] += 0
                        pts[p] = abs(v)
cnt = Counter(pts.values())
print('classe %s a0=%d B=%d Lmax=%d orbite %s : %d familles, %d polynomes, %d identiquement nuls, %d intervalles trop longs'
      % (name, a0, B, Lmax, torb, nfam, npol, nnul, big))
print('valeurs |d2| <= 40*1680 atteintes (points distincts) :', sorted(cnt.items()))
print('en unites de 1680 :', sorted(set(v/1680 for v in cnt)))
