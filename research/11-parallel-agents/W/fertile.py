"""Classes fertiles : zeros de d2 (formule fermee), verification D_c == 0 exacte, et decomposition terme a terme."""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from wlib import *
from lib import readtsv, BASE, Mof, Dc
def cub(e, N): return Fr(e**3, 3*N) - Fr(5, 6)*e*N
def decomp(E, m, e, N, Yh):
    a = ((E[0]-1)*e + E[1]*N)//m; b = (E[2]*e + (E[3]-1)*N)//m
    f = (e, N); fp = (a, b); F = (E[0]*e+E[1]*N, E[2]*e+E[3]*N)
    Q = det(mv(Yh, F), fp) + 2*det(f, fp); tiny = -Fr(E[2], N*b)
    P1 = m*Psi_cf(a, b); P0 = -m*Psi_cf(e, N)
    sm = m*(cub(a, b) - cub(e, N)) + Q + tiny
    return dict(d2=P1+P0+Q+tiny, mPsi_cp=P1, m_Psi_c=P0, Q=Q, tiny=tiny, smooth=sm, dedekind=P1+P0+Q+tiny-sm, cp=(a, b))
def classes():
    out = []
    for r in readtsv(BASE+'classes.tsv'):
        if r[2] == 'GIVES': out.append((int(r[0]), tuple(int(x) for x in r[1].split())))
    return out
if __name__ == '__main__':
    import pickle
    sel = [c for c in classes() if c[0] >= 20]
    Nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    res = {}
    for ab, w in sel:
        E = Eof(w); m = ab
        if -(E[0]+E[3]) != m*m: print('m?', w, E); continue
        Yh = Yh_matrix(E); zeros = []
        for N in range(1, Nmax+1):
            for e in range(-4*N, 4*N+1):
                if math.gcd(e, N) != 1: continue
                r = d2_closed(E, m, e, N, Yh)
                if r is None: continue
                if r[0] == 0: zeros.append((e, N))
        ok = None
        if zeros:
            M = Mof(E); D, cp = Dc(E, m, M, *zeros[0]); ok = D.iszero()
        res[(ab, w)] = zeros
        print(ab, w, 'zeros d2 (N<=%d):' % Nmax, len(zeros), zeros[:4], 'D_c==0 au 1er:', ok, flush=True)
    pickle.dump(res, open(os.path.join(HERE, 'fert_zeros.pkl'), 'wb'))
