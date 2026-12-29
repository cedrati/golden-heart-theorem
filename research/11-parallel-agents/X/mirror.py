"""Relation exacte entre une classe w et son miroir w* (mot renverse) : Eof(w*) = Eof(w)^T.
Test : c admissible pour E  ->  c* := S.c' = -1/c' admissible pour E^T, de partenaire S.c = -1/c,
et D*_{c*}(u) compare a D_c(u)."""
import sys, random
from common import *
def test(w, X=60, nmax=40, seed=1):
    E = Eof(w); m = mval(E); Et = Eof(tuple(reversed(w))); assert Et == transpose(E)
    M = Mof(E); Mt = Mof(Et); d = D2(E, m); dt = D2(Et, m)
    random.seed(seed); cnt = 0; rel = {}
    cs = [(e, N) for N in range(1, X) for e in range(-X, X) if adm(E, m, e, N)]
    random.shuffle(cs)
    for (e, N) in cs[:nmax]:
        cp = cprime(E, m, e, N)
        cs_ = norm(-cp[1], cp[0])           # S.c'
        assert adm(Et, m, *cs_)
        cps = cprime(Et, m, *cs_)
        assert cps == norm(-N, e), (cps, (-N, e))   # partenaire = S.c
        D, _ = Dc(E, m, M, e, N); Ds, _ = Dc(Et, m, Mt, *cs_)
        # compare Ds(u) with +-u^k D(u) and +-u^k D(1/u)
        c1 = D.coeffs(); c2 = Ds.coeffs()
        if D.iszero(): r = 'both0' if Ds.iszero() else 'D0only'
        elif c2 == c1: r = '+D(u)'
        elif c2 == [-x for x in c1]: r = '-D(u)'
        elif c2 == c1[::-1]: r = '+D(1/u)'
        elif c2 == [-x for x in c1[::-1]]: r = '-D(1/u)'
        else: r = 'other'
        r2 = (d(e, N), dt(*cs_))
        key = (r, 'd2*=d2' if r2[0] == r2[1] else ('d2*=-d2' if r2[0] == -r2[1] else 'd2 other'))
        rel[key] = rel.get(key, 0)+1; cnt += 1
    return E, Et, m, cnt, rel
if __name__ == '__main__':
    for w in [(1,9,11,2,2), (2,2,5,5,5), (1,1,1,7,9), (1,2,1,6,3,2,2), (1,1,2,1,6,3,3), (1,2,2), (1,4,8,3,5)]:
        E, Et, m, cnt, rel = test(w)
        print(w, 'm', m, 'E', E, 'n', cnt, rel, flush=True)
