"""GAP14 : verifications finies des enonces demontres du rapport.
(A) Familles [-8;1,3,t] et [-8;1,6,t] (orbite t=+-2) : polynome exact (AR5 + interpolation verifiee), residus admissibles,
    et |d2| >= 1680 pour tout t >= 1 admissible : borne explicite pour t >= T0, verification exacte pour t < T0.
(B) Symetries : pour chaque gamma de gap10_twins_K.json, gamma dans Gamma_0^0(14), det 1, C~_gamma nul en 8 points
    deux a deux non proportionnels (=> C~_gamma = 0, MF2).  Famille v_j = g^j v_0 (g = M_P M_w M_P^-1, P=(-8,1,6,2),
    w=(1,1,2,1,2,2)) : g^2 dans la liste, d2(v_0), d2(v_1)."""
import sys, json
sys.path.insert(0, '../AR')
from ar5lib import *
from gap10_sym import Ctilde, inG, M, inv, TEST
w, V, Q = CLASSES['twins']
print('(A)')
for pre in ([-8, 1, 3], [-8, 1, 6]):
    for t0, c, zs in fam(Q, pre, [], orbit={2, 5}):
        cs = [int(x) if x.denominator == 1 else x for x in c]
        # borne : pour t >= T, |p(t)| >= |c3| t^3 - (|c2| t^2 + |c1| t + |c0|) > 1680 des que ...
        a3, a2, a1, a0 = abs(c[3]), abs(c[2]), abs(c[1]), abs(c[0])
        T = 1
        while not (a3*T**3 - a2*T**2 - a1*T - a0 > 1680 and a3*T > a2 + a1 + a0): T += 1
        # pour t >= T : |p(t)| >= a3 t^3 - a2 t^2 - a1 t - a0 >= t^2 (a3 t - a2 - a1 - a0) croissant > 1680 (car t >= T >= 1)
        small = [(t, int(peval(c, t))) for t in range(t0, T + 14, 14) if abs(peval(c, t)) < 1680*9]
        mn = min(abs(peval(c, t)) for t in range(t0, T + 14, 14))
        assert T*T*(a3*T - a2 - a1 - a0) > 1680
        print('  [%s; t], t = %d mod 14 : d2 = %s (c0..c3) ; T = %d (T^2(|c3|T - |c2|-|c1|-|c0|) > 1680 verifie) ; min |d2| sur t < T : %d ; valeurs |d2| < 9*1680 : %s'
              % (','.join(map(str, pre)), t0, cs, T, mn, small))
print('(B)')
K = [tuple(g) for g in json.load(open('gap10_twins_K.json'))]
bad = 0
for g in K:
    f, vals, ok = Ctilde(g)
    bad += not (inG(g) and ok and f == (0, 0, 0) and all(v == 0 for v in vals))
print('  %d elements ; tous dans Gamma_0^0(14), det 1, C~ nul aux 8 points : %s ; points de test %s (deux a deux non proportionnels)' % (len(K), bad == 0, TEST))
P, wv = (-8, 1, 6, 2), (1, 1, 2, 1, 2, 2)
g = MF.mul(M(P), MF.mul(M(wv), inv(M(P)))); g2 = MF.mul(g, g)
print('  g = %s (dans Gamma_0^0(14) : %s), g^2 = %s, g^2 dans K : %s' % (g, inG(g), g2, g2 in K))
v0 = (-107, 15); v1 = MF.app(g, v0)
print('  v0 = %s, d2(v0) = %s ; v1 = g v0 = %s, d2(v1) = %s' % (v0, d2_bhk(Q, *v0), v1, d2_bhk(Q, *v1)))
