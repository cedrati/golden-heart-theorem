"""TP6 : motifs additifs (3 points) dans l'ensemble des niveaux, n <= 1e9 (donnees GAP2, completes).
L = niveaux signes non nuls k = s/unite, |k| <= K (zero exclu pour comparer a armes egales).
 deux points : densite de L, et D2 = |{(a,b) in L^2 : a - b in L}| / |L|^2 (differences qui retombent dans L)
 trois points : S3 = |{(a,b) in L^2 : a + b in L}| / |L|^2 (triplets de Schur), AP = progressions a, a+d, a+2d (d>0) / |L|^2
 reference : moyenne sur 2000 ensembles aleatoires de meme cardinal dans [-K, K] \\ {0} ; z-score."""
import os, json
import numpy as np
from math import gcd
HERE = os.path.dirname(os.path.abspath(__file__))
G = os.path.join(HERE, '..', 'GAP')
rng = np.random.default_rng(3)
def st(L):
    S = set(L); m = len(L)
    d2 = sum(1 for a in L for b in L if a - b in S and a != b)/m**2
    s3 = sum(1 for a in L for b in L if a + b in S)/m**2
    ap = sum(1 for a in L for b in L if b > a and 2*b - a in S)/m**2
    return d2, s3, ap
for name, tt, unit, K in (('twins', 2, 1680, 300), ('witness', 1, 1680, 300), ('c1835', 1, 1680, 300), ('cousin', 2, 336, 300),
                          ('twins', 1, 240, 300), ('twins', 3, 240, 300)):
    J = json.load(open(os.path.join(G, 'gap2_%s_1000000000.json' % name)))
    L = sorted(set(d*(1 if n > 0 else -1)//unit for z, Y, n, d in J['pts']
                   if min((z*Y) % 7, 7 - (z*Y) % 7) == tt and d != 0 and abs(d) <= K*unit))
    obs = st(L)
    pool = np.array([k for k in range(-K, K + 1) if k != 0])
    R = np.array([st(list(rng.choice(pool, len(L), replace=False))) for _ in range(2000)])
    z = (np.array(obs) - R.mean(0))/R.std(0)
    print('%-8s t=+-%d unite %4d |k|<=%d : |L| = %3d ; D2 = %.4f (z %+.1f) ; Schur S3 = %.4f (z %+.1f) ; AP = %.4f (z %+.1f)'
          % (name, tt, unit, K, len(L), obs[0], z[0], obs[1], z[1], obs[2], z[2]))
