"""AR6 : balayage de familles a un parametre [w ; t, tail] pres de l'axe de E.
w = [a0, a1, ..., a_{L-1}], 1 <= a_i <= B (i >= 1), 1 <= L <= Lmax, et [w ; t, tail] dans l'intervalle I (autour des
points fixes de E) pour un t ; tail de longueur <= 1 (quotients <= B) ou 2 (quotients <= 4).  Pour chaque classe t0 mod 14 admissible
(et dans l'orbite de f1 pour les jumelles), d2 est un polynome exact de degre <= 3 en t (AR5) : on cherche toutes
ses racines entieres t >= 1 du bon residu (aucune borne sur t).  usage : ar6_scan.py classe a0 B Lmax lo hi"""
import sys, itertools
from ar5lib import *
name = sys.argv[1]; a0 = int(sys.argv[2]); B = int(sys.argv[3]); Lmax = int(sys.argv[4]); lo, hi = float(sys.argv[5]), float(sys.argv[6])
w0, V, Q = CLASSES[name]
orbit = {2, 5} if name in ('twins', 'mirror') else None
tails = [[]] + [[s] for s in range(1, B + 1)] + [[s, u] for s in range(1, 5) for u in range(1, 5)]
small = {}; allp = []; nfam = npol = 0; zeros = {}; nul = []; degs = {}
def val(w):  # valeur de [w] (pointe de la famille)
    a, b, c, d = Mw(w); return a/c if c else float('inf')
for L in range(1, Lmax + 1):
    for rest in itertools.product(range(1, B + 1), repeat=L - 1):
        w = [a0] + list(rest)
        x = val(w)
        if not (lo - 0.3 <= x <= hi + 0.3): continue
        for tail in tails:
            nfam += 1
            for t0, c, zs in fam(Q, w, tail, orbit=orbit):
                npol += 1
                dg = max([k for k in range(4) if c[k] != 0], default=-1); degs[dg] = degs.get(dg, 0) + 1; allp.append((tuple(w), tuple(tail), t0, dg, c[0]))
                if zs == 'IDENTIQUEMENT NUL': nul.append((tuple(w), tuple(tail), t0)); continue
                # minimum de |d2| sur t = t0 + 14k, k >= 0 : pres de 0, des racines reelles de p et p'
                cc = [float(x) for x in c]; cand = {t0}
                for poly in (cc, [cc[1], 2*cc[2], 3*cc[3]]):
                    q = list(poly)
                    while q and q[-1] == 0: q.pop()
                    if len(q) > 1:
                        for r in np.roots(q[::-1]):
                            if abs(r.imag) < 1e-6*max(1, abs(r)):
                                k = (r.real - t0)/14
                                for kk in range(int(np.floor(k)) - 1, int(np.ceil(k)) + 2):
                                    if kk >= 0: cand.add(t0 + 14*kk)
                for t in cand:
                    v = abs(peval(c, t))
                    if v <= 5040: small.setdefault(int(v), set()).add(point(w, t, tail))
                for t in zs:
                    z, Y = point(w, t, tail); zeros.setdefault((z, Y), []).append((tuple(w), t, tuple(tail)))
print('classe %s %s : a0=%d B=%d Lmax=%d I=[%g,%g] : %d familles, %d polynomes (classes t0 mod 14) ; degres %s'
      % (name, w0, a0, B, Lmax, lo, hi, nfam, npol, dict(sorted(degs.items()))))
print('familles identiquement nulles : %d' % len(nul))
const = [r for r in allp if r[3] == 0]
print('familles a d2 constant non nul : %d ; valeurs %s' % (len(const), sorted(set(int(r[4]) for r in const))[:20]))
for r in nul[:12]: print('   NUL', r)
print('zeros isoles (racines entieres de polynomes non nuls) : %d points distincts' % len(zeros))
for (z, Y), src in sorted(zeros.items(), key=lambda kv: kv[0][1])[:25]:
    print('   x = %d/%d  FC=%s  via %s' % (z, Y, cf(z, Y), src[0]))
print('petites valeurs |d2| <= 5040 atteintes sur les familles (points distincts) :', {k: len(v) for k, v in sorted(small.items())})
for k, v in sorted(small.items()):
    for (z, Y) in sorted(v, key=lambda p: p[1])[:30]:
        print('   |d2|=%d  x=%d/%d  FC=%s' % (k, z, Y, cf(z, Y)))
# coefficient dominant selon la pointe [w]
lead = {}
for w, tail, t0, dg, c0 in allp:
    pass
