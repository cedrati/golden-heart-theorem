"""Coherence de la relation miroir avec l'asymetrie de H : sol c* = -101/753 de (1,1,1,9,7) a distance 2."""
from common import *
from farey import Strip, fdist
E2 = Eof((1,1,1,9,7)); m = mval(E2); M2 = Mof(E2)
c = (-101, 753); D, cp = Dc(E2, m, M2, *c); print('E2', E2, 'sol?', D.iszero(), "partenaire c'", cp)
S2 = Strip(E2); print('d(c) =', fdist(S2, c)[0], " d(c') =", fdist(S2, cp)[0])
E = transpose(E2)   # = Eof((7,9,1,1,1)), rotation de (1,1,1,7,9)
assert E == Eof((7,9,1,1,1))
Mx = Mof(E); cs = norm(-cp[1], cp[0]); Ds, cps = Dc(E, m, Mx, *cs)
SE = Strip(E)
print('E', E, 'S.c\' =', cs, 'sol?', Ds.iszero(), 'partenaire', cps, '= S.c ?', cps == norm(-c[1], c[0]))
print('distances pour (7,9,1,1,1): d(S.c\') =', fdist(SE, cs)[0], ' d(S.c) =', fdist(SE, cps)[0])
