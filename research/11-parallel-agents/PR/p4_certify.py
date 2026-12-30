"""Step 3b: for each starting point found in p3_stage*.jsonl, build the coincidence and check it exactly, with the code of
10-first-seeds/certify_exact.py (copied logic, Laurent polynomials of 2-heart/check_germ): the knot s/(-a) and the fraction b/s
with J(A) = +- u^k Sigma(B). Writes p4_coincidences.tsv."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); RES = os.path.dirname(os.path.dirname(HERE))
_P = os.path.join(RES, '10-first-seeds', 'ideal.py'); g = {'__file__': _P, '__name__': 'pr'}; cwd = os.getcwd()
exec(open(_P).read().split("\nif __name__")[0], g); os.chdir(cwd)
Q, im, iv, W, Eof = g['Q'], g['im'], g['iv'], g['W'], g['Eof']
src = open(os.path.join(RES, '10-first-seeds', 'certify_exact.py')).read()
def gm(e, N):
    if N == 0: return (e, 0, 0, e)
    if N == 1: return (e, -1, 1, 0)
    y = pow(e % N, -1, N); return (e, (e*y-1)//N, N, y)
def J(M):
    R = Q.rho(M); return Q.pa(Q.pa(R[1][0], Q.pm(R[1][1], {-1: 1})), Q.pm(R[1][1], {1: 1}), -1)
def certify(m, w, r, e, N):   # same steps as certify_exact.py
    E = Eof(w[r:]+w[:r]); h = im(E, W)
    p = ((E[0]-1)*e+E[1]*N)//m; q = (E[2]*e+(E[3]-1)*N)//m
    if q < 0: p, q = -p, -q
    k = gm(e, N); kp = gm(p, q); til = lambda x: im(im(W, x), W)
    A = im(im(im(iv(kp), h), til(k)), (0, -1, 1, 1)); B = im(iv(kp), k); T = (1, 1, 0, 1); n = 0
    while abs(B[2]) <= 2 and n < 6:
        g1 = im(A, iv((0, -1, 1, 1))); hh = im(iv(B), g1); P = im(im(hh, til(T)), iv(hh)); Qm = im(im(g1, til(im(im(iv(B), T), B))), iv(g1))
        A = im(im(im(iv(Qm), g1), til(P)), (0, -1, 1, 1)); B = im(im(iv(Qm), B), P); n += 1
    a, s = A[0], A[2]; b = B[0]
    if B[2] != s: return None
    j = J(A); sg = Q.rho(B)[1][0]; kk = min(j)-min(sg)
    good = any(Q.pm(sg, {kk: c}) == j for c in (1, -1)) if j and sg else False
    if s < 0: s, a, b = -s, -a, -b
    return (s, a, b) if good else None
if __name__ == '__main__':
    out = ['# exact coincidences (J(A) = +- u^k Sigma(B), Laurent polynomials) for classes found fertile, a-b >= 35', 'a-b\tword\ts\ta\tb']
    bad = []
    for fn in sorted(f for f in os.listdir(HERE) if f.startswith('p3_stage') and f.endswith('.jsonl')):
        for l in open(os.path.join(HERE, fn)):
            z = json.loads(l)
            if not z['found']: continue
            r, e, N = z['rot_e_N']; c = certify(z['m'], tuple(z['word']), r, e, N)
            if c: out.append('%d\t%s\t%d\t%d\t%d' % (z['m'], ' '.join(map(str, z['word'])), *c))
            else: bad.append((z['m'], z['word']))
            print(z['m'], z['word'], c, flush=True)
    open(os.path.join(HERE, 'p4_coincidences.tsv'), 'w').write('\n'.join(out) + '\n')
    print('certified', len(out) - 2, 'not certified', bad)
