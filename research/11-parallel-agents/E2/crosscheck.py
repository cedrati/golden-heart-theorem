"""Independent cross-check: true D_c (C/lib.py, Laurent polynomial) -> Q(1) = d2, versus O/fastd2.py and
versus the mod-4 table prediction of mod4.py (d2 mod 2 = coeff of x^2 of Dbar(E mod 4, f, f')).
Run: python3 crosscheck.py"""
import sys, os, pickle, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../C')); sys.path.insert(0, HERE)
from lib import Mof, Dc
from flint import fmpz_poly
import mod4
R = pickle.load(open(os.path.join(HERE, 'census.pkl'), 'rb'))
random.seed(1); bad = 0; n = 0
for r in random.sample(R, 60):
    E, m = r['E'], r['m']; M = Mof(E)
    for e, N, v in r['pts'][:8]:
        D, cp = Dc(E, m, M, e, N)
        P = D.p; q, rem = divmod(P, fmpz_poly([1, -2, 1])); assert rem == 0
        d2 = int(q(1))
        pred = mod4.Dbar(tuple(x % 4 for x in E), (e % 4, N % 4), (cp[0] % 4, cp[1] % 4)) >> 2
        n += 1
        if abs(d2) != abs(v) or d2 % 2 != pred: bad += 1; print('MISMATCH', r['w'], e, N, d2, v, pred)
print('checked', n, 'points, mismatches', bad)
