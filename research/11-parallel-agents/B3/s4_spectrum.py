"""Task 3: the 'cyclotomic spectrum' of the class braid, for all 1309 classes (exact, sympy Poly over ZZ).
Theta(u) ~ tr(Pi * uK0) / (u^4-u^2+1), Pi = prod (u rho(T))^{c1} (u rho(L))^{c2} ... ; Alexander(closure beta_w) = Theta^2 / t.
We record, in the variable q = u^2, the multiplicity of each cyclotomic Phi_n(q) in Theta, and the degree of the rest."""
import sympy as sp, sys, collections
u = sp.symbols('u'); Z = sp.ZZ
P_ = lambda c: sp.Poly(c, u, domain=Z)
uT = [[P_(u**2), P_(u)], [P_(0), P_(1)]]; uL = [[P_(u**2), P_(0)], [P_(u), P_(1)]]
uK = [[P_(u**2 - 1), P_(u)], [P_(u), P_(1 - u**2)]]
def mm(A, B): return [[A[i][0]*B[0][j] + A[i][1]*B[1][j] for j in range(2)] for i in range(2)]
def theta(w):
    M = [[P_(1), P_(0)], [P_(0), P_(1)]]
    for k, c in enumerate(w):
        G = uT if k % 2 == 0 else uL
        for _ in range(c): M = mm(M, G)
    X = mm(M, uK); tr = X[0][0] + X[1][1]
    q, r = sp.div(tr, P_(u**4 - u**2 + 1)); assert r.is_zero
    # strip powers of u
    while q.eval(0) == 0: q = sp.Poly(sp.quo(q, P_(u)), u, domain=Z)
    return q
CYC = {}
def cyc(n):
    if n not in CYC: CYC[n] = P_(sp.cyclotomic_poly(n, u**2) if False else sp.cyclotomic_poly(n, u).subs(u, u**2))
    return CYC[n]
def spectrum(w):
    q = theta(w); D = q.degree(); sp_ = {}
    # Theta is a polynomial in u^2 (checked) ; test Phi_n(u^2)
    for n in range(1, 2 * D + 2):
        if sp.totient(n) * 2 <= q.degree():
            e = 0; C = cyc(n)
            while True:
                qq, r = sp.div(q, C)
                if not r.is_zero: break
                q = qq; e += 1
            if e: sp_[n] = e
    return sp_, D, q.degree()
if __name__ == '__main__':
    rows = []
    for line in open('../../10-first-seeds/classes.tsv'):
        if line.startswith('#') or line.startswith('a-b'): continue
        f = line.rstrip('\n').split('\t'); m = int(f[0]); w = tuple(int(x) for x in f[1].split()); st = f[2]
        rows.append((m, w, st))
    mmax = int(sys.argv[1]) if len(sys.argv) > 1 else 34
    out = []
    for m, w, st in rows:
        if m > mmax or sum(w) > 80: continue
        s, D, rest = spectrum(w)
        out.append(f'{m}\t{" ".join(map(str,w))}\t{st}\t{sum(w)%2}\t{D}\t{rest}\t' + ' '.join(f'{n}^{e}' for n, e in sorted(s.items())))
    open('s4_spectrum.tsv', 'w').write('# classes with word sum <= 80 only (skips the long words, e.g. single letters m^2)\n# m\tword\tstatus\tsum mod 2\tdeg Theta (u)\tdeg non-cyclotomic rest (u)\tPhi_n(q)^e dividing Theta, q=u^2\n' + '\n'.join(out) + '\n')
    print(len(out), 'classes')
