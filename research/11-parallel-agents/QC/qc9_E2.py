"""QC9 : la symetrie hyperbolique.  g_E2 = D^-1 V E^2 V^-1 D (D = diag(14,1)) est dans Gamma_0^0(14) et fixe Q_cl pour l'action affine
(d2(E^2 f) = d2(f)).  Controle pour les 6 classes : le stabilisateur affine contient toujours un element hyperbolique ;
les classes fertiles ont en plus les paraboliques de leurs sols (QC7)."""
from qclib import *
for key, (w, V, Q) in DATA.items():
    cl = MF.setup(w); E = cl['E']; E2 = MF.mul(E, E)
    Vi = (V[3], -V[1], -V[2], V[0])
    g = MF.mul(MF.mul(V, E2), Vi)               # sur (14z, Y)
    gx = (g[0], Fr(g[1], 14), 14*g[2], g[3])     # sur (z, Y)
    assert all(Fr(x).denominator == 1 for x in gx)
    gx = tuple(int(x) for x in gx)
    ok = gx[1] % 14 == 0 and gx[2] % 14 == 0
    fixed = aff(Q, gx, r_H(gx)) == tuple(Fr(x) for x in Q)
    print('%-6s g_E2 = %s ; dans Gamma_0^0(14) : %s ; trace %d ; Q_cl|g + r_g = Q_cl : %s' % (key, gx, ok, gx[0]+gx[3], fixed))
