"""Does rho mod (p^a, (u-1)^3) factor through SL2(Z/N)?  General ring Z/q[x]/x^3, u = 1+x.
BFS on pairs (g mod N, rho value); consistency <=> factorisation.
Then: finite check of d2 mod 4 (q = 4) using the relations (E-I) f = m f',
(E-I) f' = -m f - (m^2+2) f' modulo N.
Run: python3 mod8.py q N"""
import sys, itertools
from collections import Counter
q = int(sys.argv[1]); N = int(sys.argv[2])
def rmul(a, b):
    return tuple(sum(a[i]*b[k-i] for i in range(k+1)) % q for k in range(3))
def radd(a, b): return tuple((x+y) % q for x, y in zip(a, b))
def rneg(a): return tuple((-x) % q for x in a)
ONE = (1, 0, 0); ZERO = (0, 0, 0)
U = (1, 1, 0); UI = (1, q-1, 1)
assert rmul(U, UI) == ONE
def mm(A, B):
    return tuple(radd(rmul(A[2*i], B[j]), rmul(A[2*i+1], B[2+j])) for i in (0, 1) for j in (0, 1))
TB = (U, ONE, ZERO, UI); SB = (ZERO, rneg(ONE), ONE, ZERO)
def mN(A, B): return tuple((A[2*i]*B[j] + A[2*i+1]*B[2+j]) % N for i in (0, 1) for j in (0, 1))
TN = (1, 1, 0, 1); SN = (0, N-1, 1, 0)
phi = {(1, 0, 0, 1): (ONE, ZERO, ZERO, ONE)}; fr = [(1, 0, 0, 1)]; ok = True
while fr and ok:
    nf = []
    for g in fr:
        for G, GB in ((TN, TB), (SN, SB)):
            h = mN(g, G); v = mm(phi[g], GB)
            if h in phi:
                if phi[h] != v: ok = False; break
            else: phi[h] = v; nf.append(h)
        if not ok: break
    fr = nf
print('q=%d N=%d factorisation through SL2(Z/N):' % (q, N), ok, len(phi))
if not ok: sys.exit()
for g in list(phi)[:200]:
    for h in list(phi)[:200]:
        assert phi[mN(g, h)] == mm(phi[g], phi[h])
def lift_sl(f):
    for b, d in itertools.product(range(N), repeat=2):
        if (f[0]*d - b*f[1]) % N == 1: return (f[0] % N, b, f[1] % N, d)
D2 = (ZERO, ZERO, ZERO)
DEL = radd(U, rneg(UI))
K0B = (DEL, ONE, ONE, rneg(DEL))
def Dbar(E, f, fp):
    h = (E[1], E[0], E[3], E[2])
    M = mm(phi[h], K0B); M = (radd(M[0], rneg(ONE)), M[1], M[2], radd(M[3], rneg(ONE)))
    gf = phi[lift_sl(f)]; gp = phi[lift_sl(fp)]
    v = (gf[0], gf[2]); w = (gp[0], gp[2])
    Mv = (radd(rmul(M[0], v[0]), rmul(M[1], v[1])), radd(rmul(M[2], v[0]), rmul(M[3], v[1])))
    return radd(rmul(Mv[0], w[1]), rneg(rmul(Mv[1], w[0])))
def typ(E):
    e = tuple(x % 2 for x in E)
    if e == (1, 0, 0, 1): return 'id'
    if (e[0]+e[3]) % 2 == 0: return 'inv'
    return 'ord3'
res = Counter()
prim = [f for f in itertools.product(range(N), repeat=2) if f[0] % 2 or f[1] % 2]
for E in itertools.product(range(N), repeat=4):
    if (E[0]*E[3] - E[1]*E[2]) % N != N-1: continue
    t = typ(E)
    for m in range(N):
        if (E[0] + E[3] + m*m) % N: continue
        for f in prim:
            Af = ((E[0]-1)*f[0] + E[1]*f[1], E[2]*f[0] + (E[3]-1)*f[1])
            for fp in prim:
                if (Af[0] - m*fp[0]) % N or (Af[1] - m*fp[1]) % N: continue
                Afp = ((E[0]-1)*fp[0] + E[1]*fp[1], E[2]*fp[0] + (E[3]-1)*fp[1])
                if any((Afp[i] + m*f[i] + (m*m+2)*fp[i]) % N for i in (0, 1)): continue
                res[(t, m % 4, Dbar(E, f, fp))] += 1
for k in sorted(res): print(k, res[k])
