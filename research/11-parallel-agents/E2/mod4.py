"""Reduction of rho modulo (2, (u-1)^3) and finite check of d2 mod 2.
R = F2[x]/x^3, u = 1+x.  Elements of R = 3-bit ints (bit i = coeff of x^i).
1. rho_bar(T) = (u, 1; 0, u^-1), rho_bar(S) = (0,1;1,0) (signs vanish mod 2).
2. Build phi : SL2(Z/4) -> GL2(R) by BFS on generators T,S and check it is a
   well defined homomorphism (48*48 products).  Then rho_bar = phi o (mod 4).
3. For every datum (with also A f' = -m f - (m^2+2) f', a consequence of
   A^2 + (m^2+2) A + m^2 I = 0, i.e. Cayley-Hamilton with det E=-1, tr E=-m^2)
   (E mod 4, f mod 4, f' mod 4, m mod 4) compatible with
   (E-I) f = m f', compute D_bar = det(M v_c, v_c') in R; d2 mod 2 = coeff x^2.
Run: python3 mod4.py"""
import itertools
def rmul(a, b):
    r = 0
    for i in range(3):
        if a >> i & 1:
            r ^= (b << i)
    return r & 7
def radd(a, b): return a ^ b
U = 0b011; UI = 0b111  # 1+x, 1+x+x^2
assert rmul(U, UI) == 1
def mm(A, B):
    return tuple(radd(rmul(A[2*i], B[j]), rmul(A[2*i+1], B[2+j])) for i in (0, 1) for j in (0, 1))
I_R = (1, 0, 0, 1)
TB = (U, 1, 0, UI); SB = (0, 1, 1, 0)
def m4(A, B): return tuple((A[2*i]*B[j] + A[2*i+1]*B[2+j]) % 4 for i in (0, 1) for j in (0, 1))
T4 = (1, 1, 0, 1); S4 = (0, 3, 1, 0)
phi = {(1, 0, 0, 1): I_R}; frontier = [(1, 0, 0, 1)]
while frontier:
    nf = []
    for g in frontier:
        for G4, GB in ((T4, TB), (S4, SB)):
            h = m4(g, G4); v = mm(phi[g], GB)
            if h in phi:
                assert phi[h] == v, 'phi not well defined'
            else:
                phi[h] = v; nf.append(h)
    frontier = nf
assert len(phi) == 48
for g in phi:
    for h in phi:
        assert phi[m4(g, h)] == mm(phi[g], phi[h])
print('phi : SL2(Z/4) -> GL2(F2[x]/x^3) is a homomorphism; image size', len(set(phi.values())))
KER = [g for g in phi if phi[g] == I_R]
print('kernel of phi:', KER)

def phiZ(g):
    return phi[tuple(x % 4 for x in g)]
def lift_sl(f):
    """some g in SL2(Z/4) with first column f (f primitive mod 2)"""
    for b, d in itertools.product(range(4), repeat=2):
        if (f[0]*d - b*f[1]) % 4 == 1:
            return (f[0] % 4, b, f[1] % 4, d)
K0B = (0b100, 1, 1, 0b100)  # Delta = u - u^-1 = x^2 mod 2
def Dbar(E, f, fp):
    """E in GL2(Z/4), det -1; h = E W; M = rho(h) K0 - I; D = det(M v_f, v_fp)"""
    h = (E[1], E[0], E[3], E[2])
    M = mm(phiZ(h), K0B); M = (M[0] ^ 1, M[1], M[2], M[3] ^ 1)
    gf = phiZ(lift_sl(f)); gp = phiZ(lift_sl(fp))
    v = (gf[0], gf[2]); w = (gp[0], gp[2])
    Mv = (radd(rmul(M[0], v[0]), rmul(M[1], v[1])), radd(rmul(M[2], v[0]), rmul(M[3], v[1])))
    return radd(rmul(Mv[0], w[1]), rmul(Mv[1], w[0]))
def typ(E):
    e = tuple(x % 2 for x in E)
    if e == (1, 0, 0, 1): return 'id'
    if (e[0]*e[0] + e[1]*e[2]) % 2 == 1 and (e[0]+e[3]) % 2 == 0: return 'inv'
    return 'ord3'
if __name__ == '__main__':
    from collections import Counter
    res = Counter()
    for E in itertools.product(range(4), repeat=4):
        if (E[0]*E[3] - E[1]*E[2]) % 4 != 3: continue
        t = typ(E)
        for m in range(4):
            if (E[0] + E[3] + m*m) % 4: continue  # tr E = -m^2
            for f in itertools.product(range(4), repeat=2):
                if f[0] % 2 == 0 and f[1] % 2 == 0: continue
                Af = ((E[0]-1)*f[0] + E[1]*f[1], E[2]*f[0] + (E[3]-1)*f[1])
                for fp in itertools.product(range(4), repeat=2):
                    if fp[0] % 2 == 0 and fp[1] % 2 == 0: continue
                    if (Af[0] - m*fp[0]) % 4 or (Af[1] - m*fp[1]) % 4: continue
                    Afp = ((E[0]-1)*fp[0] + E[1]*fp[1], E[2]*fp[0] + (E[3]-1)*fp[1])
                    if any((Afp[i] + m*f[i] + (m*m+2)*fp[i]) % 4 for i in (0, 1)): continue
                    D = Dbar(E, f, fp)
                    res[(t, m, D & 3, D >> 2)] += 1
    for k in sorted(res): print(k, res[k])
