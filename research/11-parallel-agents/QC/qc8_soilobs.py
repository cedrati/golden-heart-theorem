"""QC8 : test d'obstruction 'sol'.  Un sol (coincidence) en x0 <=> Q_cl est fixe par pi_x0 pour l'action affine (QC7, calcule)
<=> Q_cl est dans L_x0 = B0 + Q l^2.  L'ensemble des Q ENTIERES de L_x0 est Q_base + Z k l^2 (ou vide).
Comme l'action affine preserve Z^3 et envoie L_x0 sur L_{g x0}, une classe a un sol dans l'orbite t <=> l'orbite affine de Q_cl
rencontre L_{x_t} cap Z^3.  Invariant mod M : inv_M(Q) = min de l'orbite affine de Q mod M (QC2).
S_t(M) = { inv_M(Q_base + n k l^2) : n mod M }.  Obstruction (mod M) pour la classe dans l'orbite t <=> inv_M(Q_cl) notin S_t(M)."""
import sys
from qclib import *
from qc2_orbits import orbit, gens
from qc7_cusp import germ
G = gens(11)
def rep(t):
    for Y in range(1, 50):
        for z in range(1, 50):
            if inX(z, Y) and (z*Y) % 7 == t: return (z, Y)
def int_line(z0, Y0):
    B0 = germ(z0, Y0); l2 = (Y0*Y0, -2*z0*Y0, z0*z0)
    den = 1
    for x in B0: den = den*x.denominator // gcd(den, x.denominator)
    sols = [k for k in range(den) if all((B0[i] + Fr(k, den)*l2[i]).denominator == 1 for i in range(3))]
    if not sols: return None
    lam = Fr(sols[0], den); step = Fr(sols[1] - sols[0], den) if len(sols) > 1 else Fr(1)
    base = tuple(int(B0[i] + lam*l2[i]) for i in range(3))
    stepv = tuple(step*l2[i] for i in range(3)); assert all(x.denominator == 1 for x in stepv)
    return base, tuple(int(x) for x in stepv)
Ms = [int(a) for a in sys.argv[1:]] or [3, 4, 5, 7, 8, 9, 16, 25, 27, 32, 49]
lines = {}
for t in range(1, 7):
    z0, Y0 = rep(t); L = int_line(z0, Y0); lines[t] = L
    print('t=%d representant x_t = %d/%d ; L cap Z^3 : %s' % (t, z0, Y0, 'vide' if L is None else 'Q_base=%s + n*%s' % L))
    if L is not None:
        assert d2_x(L[0], z0, Y0) == 0
print()
for M in Ms:
    inv = {k: min(orbit(DATA[k][2], M, G, False)) for k in DATA}
    S = {}
    for t, L in lines.items():
        if L is None: S[t] = set(); continue
        S[t] = {min(orbit(add(L[0], tuple(n*x for x in L[1])), M, G, False)) for n in range(M)}
    row = []
    for k in DATA:
        ok = [t for t in range(1, 7) if inv[k] in S[t]]
        row.append('%s:%s' % (k, ok))
    print('M=%2d  |S_t| = %s ; orbites t ou un sol reste possible : %s' % (M, [len(S[t]) for t in range(1, 7)], '  '.join(row)))
    sys.stdout.flush()
