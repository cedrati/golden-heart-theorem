"""GAP11 : reduction des points de petit niveau par le groupe K0 = <E, gamma_i> (gamma_i : elements de Gamma' avec
C~ = 0 trouves par gap10).  Descente gloutonne sur n (E-invariant) : on applique gamma_i^{+-1} tant que |n| diminue.
Sortie : nombre de 'coeurs' (minima locaux, modulo E) par niveau.  n <= 1e9 (gap2), |k| <= 40."""
import json, sys
from collections import defaultdict
from gaplib import *
CLS = sys.argv[1] if len(sys.argv) > 1 else 'twins'; T0 = int(sys.argv[2]) if len(sys.argv) > 2 else 2
NN = sys.argv[3] if len(sys.argv) > 3 else "1000000000"
I = info(CLS); A, B, C = (int(x) for x in I['N']); E = tuple(int(x) for x in I['EzY'])
K = [tuple(g) for g in json.load(open('gap10_%s_K.json' % CLS))]
def inv(g): a, b, c, d = g; return (d, -b, -c, a)
GEN = K + [inv(g) for g in K]
def nval(v): z, Y = v; return abs(A*z*z + B*z*Y + C*Y*Y)
def nz(v): return v if v[1] > 0 else (-v[0], -v[1])
def Ered(v):
    """representant canonique de l'E-orbite : plus petit Y (puis z) parmi E^j v, |j| <= 8"""
    best = nz(v); w = v; u = v; Ei = (-E[3], E[1], E[2], -E[0])
    for _ in range(8):
        w = nz(MF.app(E, w)); u = nz(MF.app(Ei, u))
        for x in (w, u):
            if (x[1], x[0]) < (best[1], best[0]): best = x
    return best
def descend(v):
    v = Ered(v); n = nval(v)
    while True:
        best = None
        for g in GEN:
            w = Ered(MF.app(g, v)); m = nval(w)
            if m < n and (best is None or m < best[0]): best = (m, w)
        if best is None: return v, n
        n, v = best
J = json.load(open("gap2_%s_%s.json" % (CLS, NN)))
lev = defaultdict(set); cnt = defaultdict(int)
for z, Y, n, d in J['pts']:
    if orbit_t(z, Y) != T0 or abs(d) > 40*1680: continue
    k = d*(1 if n > 0 else -1)//1680
    core, nc = descend((z, Y)); lev[abs(k)].add((core, nc)); cnt[abs(k)] += 1
print('%s t=+-%d : |K0 gen| = %d' % (CLS, T0, len(K)))
for k in sorted(lev):
    cs = sorted(lev[k], key=lambda c: c[1])
    print('  |k|=%2d : %4d orbites (n<=N) -> %3d coeurs ; n des coeurs : %s' % (k, cnt[k], len(cs), [c[1] for c in cs][:12]))
