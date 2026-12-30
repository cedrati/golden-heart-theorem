"""AR2 : symetries exactes de la partie 'Dedekind + cubique' P = d2 - Q_cl.
P(z,Y) := 1120 [A(z,14Y) - A(14z,Y)] - 25610 z^3/Y  (meme P pour toutes les classes de m = 28, MU4).
Preuve ecrite (rapport, AR2) : pour z, Y > 0 premiers entre eux et a 14, la reciprocite A(h,k)+A(k,h)=phi(h,k)
appliquee a (z,14Y) et (14z,Y) donne P(z,Y) = P(Y,z) ; P est impair en z.  D'ou, pour toute classe,
   (i)  d2(z,Y) - d2(Y,z)  = (a - c)(z^2 - Y^2)        [echange]
   (ii) d2(z,Y) + d2(-Y,z) = (a + c)(z^2 + Y^2)        [S]
   (iii) 'non reduit' : pour z > 0, d2 = Q(z,Y) - 25610 Y^3/z - 1120 [A(14Y,z) - A(Y,14z)].
On verifie ici (i)-(iii) exactement (Fraction) sur des tirages, pour les 6 classes."""
import random
from fractions import Fraction as Fr
from arlib import *
random.seed(2)
def P(z, Y):
    if Y < 0: z, Y = -z, -Y
    return 1120*(A_bhk(z, 14*Y) - A_bhk(14*z, Y)) - Fr(25610*z**3, Y)
for name, (w, V, Q) in CLASSES.items():
    a, b, c = Q; bad = [0, 0, 0]; n = 0
    while n < 400:
        z = random.choice([1, -1])*random.randint(1, 10**random.randint(1, 9)); Y = random.randint(1, 10**random.randint(1, 9))
        if not admissible_zY(z, Y): continue
        n += 1
        d = lambda u, v: P(u, v) + Qv(Q, u, v)
        bad[0] += d(z, Y) - d(Y, z) != (a - c)*(z*z - Y*Y)
        bad[1] += d(z, Y) + d(-Y, z) != (a + c)*(z*z + Y*Y)
        if z > 0:
            bad[2] += d(z, Y) != Qv(Q, z, Y) - Fr(25610*Y**3, z) - 1120*(A_bhk(14*Y, z) - A_bhk(Y, 14*z))
    print('%-8s (i) echecs %d  (ii) echecs %d  (iii) echecs %d   / %d   a-c = %d, a+c = %d' % (name, *bad, n, a - c, a + c))
# coherence avec MF.d2 aux points images (les images sont admissibles : meme condition)
w, V, Q = CLASSES['twins']; cl = MF.setup(w); bad = 0; n = 0
for _ in range(300):
    z = random.randint(-500, 500); Y = random.randint(1, 500)
    if not admissible_zY(z, Y): continue
    for (u, v) in ((z, Y), (Y, z), (-Y, z)):
        f = f_of_zY(V, u, v); n += 1
        bad += MF.d2(cl, f) != d2_bhk(Q, u, v) if v > 0 else MF.d2(cl, f) != d2_bhk(Q, -u, -v)
print('twins : d2_bhk = MF.d2 aux points (z,Y), (Y,z), (-Y,z) : echecs %d / %d' % (bad, n))
