"""GAP9 : familles de quasi-zeros obtenues en repetant un bloc de la fraction continue.
x_j = [P; w^j] (colonne v_j = M_P M_w^j e1).  gamma = M_P M_w M_P^{-1}.  On teste :
(a) d2(v_j) pour j = 0..6 (exact) ; (b) gamma dans Gamma_0^0(14) ? (c) d2(gamma u) - d2(u) sur des u aleatoires (C~_gamma = 0 ?)."""
import random
from fractions import Fraction as Fr
from gaplib import *
I = info('twins'); Q = I['Q']
def M(w):
    g = (1, 0, 0, 1)
    for a in w: g = MF.mul(g, (a, 1, 1, 0))
    return g
def col(g): return (g[0], g[2])
def d2v(v):
    z, Y = v
    if Y < 0: z, Y = -z, -Y
    if not admissible_zY(z, Y): return None
    return d2_bhk(Q, z, Y)
def inv(g):
    a, b, c, d = g; D = a*d - b*c; return (d*D, -b*D, -c*D, a*D)
FAMS = [((-8, 1, 6, 2), (1, 1, 2, 1, 2, 2), ()), ((-8, 1, 6, 2, 1), (3, 1, 2, 2, 1), ()), ((-8, 1, 3, 3, 5), (1, 4), ()),
        ((-8, 1, 3), (4, 1, 2, 2, 1, 7, 1, 4), ()),]
def run(P, w, T, J=6, out=print):
    MP = M(P); Mw = M(w); MT = M(T); g = MF.mul(MP, MF.mul(Mw, inv(MP)))
    vals = []
    for j in range(J + 1):
        h = MP
        for _ in range(j): h = MF.mul(h, Mw)
        h = MF.mul(h, MT); v = col(h)
        z, Y = (v if v[1] > 0 else (-v[0], -v[1]))
        n = abs(int(I['N'][0]*z*z + I['N'][1]*z*Y + I['N'][2]*Y*Y))
        d = d2v(v); vals.append((j, n, None if d is None else int(d)))
    in14 = g[1] % 14 == 0 and g[2] % 14 == 0
    # cocycle de gamma (si dans Gamma') : d2(g u) - d2(u) sur des u admissibles
    diffs = set()
    if in14:
        for _ in range(40):
            Y = random.randrange(1, 300); z = random.randrange(-3000, 3000)
            if not admissible_zY(z, Y): continue
            u2 = MF.app(g, (z, Y)); a = d2v(u2)
            if a is None: continue
            diffs.add(int(a - d2_bhk(Q, z, Y)) == 0)
    out('P=%s w=%s T=%s : det M_w = %d, gamma = %s, dans Gamma_0^0(14) : %s, tr = %d ; d2(gamma u) = d2(u) pour u aleatoires : %s'
        % (P, w, T, Mw[0]*Mw[3] - Mw[1]*Mw[2], g, in14, g[0] + g[3], diffs))
    out('    (j, n, d2) : %s' % vals)
    return vals
if __name__ == '__main__':
    random.seed(1)
    for P, w, T in FAMS: run(P, w, T)
