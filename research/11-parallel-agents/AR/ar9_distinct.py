"""AR9 : combien de polynomes de famille DISTINCTS ?  (au signe pres ; t remplace par t0 + 14 s pour comparer
des classes differentes : on normalise en s = (t - t0)/14 et on garde aussi la valeur t0).
Si leur nombre saturait quand B, Lmax croissent, la sterilite se ramenerait a un nombre fini de polynomes."""
import sys, itertools
from ar5lib import *
name = sys.argv[1]; a0 = int(sys.argv[2]); lo, hi = float(sys.argv[3]), float(sys.argv[4])
w0, V, Q = CLASSES[name]; orbit = {2, 5} if name == 'twins' else None
def norm(c, t0):
    # coefficients en s, t = t0 + 14 s
    import sympy as sp
    s = sp.Symbol('s'); t = t0 + 14*s
    p = sp.Poly(sp.expand(sum(sp.Rational(x.numerator, x.denominator)*t**k for k, x in enumerate(c))), s)
    co = tuple(p.all_coeffs())
    if co and co[0] < 0: co = tuple(-x for x in co)
    return co
for B, L in ((4, 3), (6, 3), (6, 4), (8, 4), (10, 4)):
    tot = 0; S = set(); Sv = set()
    for l in range(1, L + 1):
        for rest in itertools.product(range(1, B + 1), repeat=l - 1):
            w = [a0] + list(rest); a, b, c, d = Mw(w)
            if not (lo - 0.3 <= a/c <= hi + 0.3): continue
            for tail in [[]] + [[s] for s in range(1, B + 1)]:
                for t0, co, zs in fam(Q, w, tail, orbit=orbit):
                    tot += 1; S.add(norm(co, t0))
    print('%s B=%d Lmax=%d : %d polynomes, %d distincts (en s, au signe pres)' % (name, B, L, tot, len(S)), flush=True)
