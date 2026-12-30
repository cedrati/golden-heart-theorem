"""QC1 : (a) bijection admissibles <-> X = {z/Y : gcd(z,Y)=1, (zY,14)=1} ; (b) cocycle r_H entier ? ;
(c) changement de V : Q' = Q|g + r_g redonne d2 (controle contre MF.d2) ; (d) discriminant, contenu, signe de Q' : non invariants."""
import random
from qclib import *
rng = random.Random(1)
# (a)
for key, (w, V, Q) in DATA.items():
    cl = MF.setup(w); A = cl['A']
    Vi = (V[3], -V[1], -V[2], V[0])   # det V = 1
    bad1 = bad2 = n1 = n2 = 0
    for N in range(1, 60):
        for e in range(-3*N, 3*N):
            f = (e, N)
            if gcd(e, N) != 1: continue
            adm = MF.admissible(cl, f)
            y1, Y = MF.app(V, f)
            img = (y1 % 14 == 0) and inX(y1//14, Y)
            n1 += 1; bad1 += adm != img
    print(key, w, ': admissible <=> V f in (14z,Y), z/Y in X : desaccords %d / %d' % (bad1, n1))
# (b)+(c)
gs = [(1, 14, 0, 1), (1, 0, 14, 1), (-1, 0, 0, -1)] + [rand_gamma(rng) for _ in range(12)]
dens = set(); rs = {}
for g in gs:
    r = r_H(g); rs[g] = r
    dens |= {x.denominator for x in r}
print('(b) denominateurs des coefficients de r_g sur %d elements : %s' % (len(gs), sorted(dens)))
print('    r_T14 =', rs[(1, 14, 0, 1)], ' ; r_L14 =', rs[(1, 0, 14, 1)])
from math import gcd as g_
cont = 0
for r in rs.values():
    for x in r: cont = g_(cont, int(x))
print('    pgcd des coefficients des r_g :', cont)
for key, (w, V, Q) in DATA.items():
    cl = MF.setup(w); bad = n = 0; out = []
    for g in gs[:8]:
        Q2 = aff(Q, g, rs[g])
        a, b, c, d = g
        # V' f = (14 z', Y') avec (z,Y) = g (z',Y') : (z',Y') = g^{-1}(z,Y)
        for N in range(1, 25):
            for e in range(-2*N, 2*N):
                f = (e, N)
                if gcd(e, N) != 1 or not MF.admissible(cl, f) or MF.app(cl['A'], f)[1] == 0: continue
                y1, Y = MF.app(V, f); z = y1//14
                zp, Yp = d*z - b*Y, -c*z + a*Y
                if Yp == 0: continue
                n += 1; bad += d2_x(Q2, zp, Yp) != MF.d2(cl, f)
        disc = Q2[1]**2 - 4*Q2[0]*Q2[2]
        cnt = 0
        for x in Q2: cnt = g_(cnt, int(x))
        out.append('disc=%d %s contenu=%d' % (disc, 'def' + ('-' if Q2[0] < 0 else '+') if disc < 0 else 'indef', cnt))
    print('(c) %s : d2 = Y\'^2[H + Q\'] apres changement de V : echecs %d / %d' % (key, bad, n))
    print('(d)   Q\' pour T14, L14, -I et 5 elements aleatoires :', ' | '.join(out))
