"""S3 (tache A3) : le test d'obstruction 'sol' de QC8, refait par intersection directe, a plus de modules et avec PLUSIEURS
representants x_t par orbite t (pour verifier qu'un seul suffit).
Sol dans l'orbite t  <=>  il existe g in Gamma_0^0(14), n in Z : Q_cl = (Q_base + n*step)|g + r_g   (QC7/QC8 ; L_x cap Z^3 = Q_base + Z step).
Test mod M (condition necessaire, et la plus forte possible a ce module) : orbite affine de Q_cl mod M  cap  {Q_base + n step mod M} non vide.
Sortie : pour chaque M et chaque classe, les t ou un sol reste possible, pour chaque representant."""
import sys, time
from qc2lib import *
from qc7_cusp import germ
def int_line(z0, Y0):
    B0 = germ(z0, Y0); l2 = (Y0*Y0, -2*z0*Y0, z0*z0)
    den = 1
    for x in B0: den = den*x.denominator // gcd(den, x.denominator)
    sols = [k for k in range(2*den) if all((B0[i] + Fr(k, den)*l2[i]).denominator == 1 for i in range(3))]
    if not sols: return None
    lam = Fr(sols[0], den); step = Fr(sols[1] - sols[0], den)
    base = tuple(int(B0[i] + lam*l2[i]) for i in range(3)); stepv = tuple(step*l2[i] for i in range(3))
    assert all(x.denominator == 1 for x in stepv)
    return base, tuple(int(x) for x in stepv)
reps = {}
for t in range(1, 7):
    L = []
    for Y in range(1, 60):
        for z in range(1, 200):
            if inX(z, Y) and (z*Y) % 7 == t and (Y == 1 or Y > 5) and len(L) < 3 and all(Y != y for _, y in L): L.append((z, Y))
    reps[t] = L
lines = {}
for t in range(1, 7):
    for x in reps[t]:
        Lx = int_line(*x); assert Lx is not None and d2_x(Lx[0], *x) == 0 and d2_x(add(Lx[0], Lx[1]), *x) == 0
        lines[(t, x)] = Lx
print('representants x_t (3 par orbite t) :', reps)
G = genset('A', 101)
Ms = [int(a) for a in sys.argv[1:]] or [32, 64, 128, 256, 49, 343, 98, 196, 224, 1568, 3, 9, 27, 81, 5, 25, 125, 11, 13, 17, 19, 23]
t0 = time.time()
for M in Ms:
    row = []; consistent = True
    for k in DATA:
        O = orbitM(Qint(k), M, G)
        ok_by_rep = []
        for r in range(3):
            ok = []
            for t in range(1, 7):
                base, st = lines[(t, reps[t][r])]
                hit = any(((base[0]+n*st[0]) % M, (base[1]+n*st[1]) % M, (base[2]+n*st[2]) % M) in O for n in range(M))
                if hit: ok.append(t)
            ok_by_rep.append(tuple(ok))
        consistent &= len(set(ok_by_rep)) == 1
        row.append('%s:%s' % (k, list(ok_by_rep[0]) if len(set(ok_by_rep)) == 1 else ok_by_rep))
    print('M=%4d (|orb|=%d) : t ou un sol reste possible : %s ; meme reponse pour les 3 representants : %s  [%.0fs]'
          % (M, len(O), '  '.join(row), consistent, time.time()-t0))
    sys.stdout.flush()
