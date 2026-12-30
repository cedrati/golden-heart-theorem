"""TI step 3: unit-circle roots of Theta and of F = N6*Theta - delta^2 (exact, sympy factorisation).
Classes with sum(word) <= SMAX (all fertile have sum <= 67). Writes ti3_circle.tsv (OPEN rows go to ti3_twins.tsv)."""
import os, sys, pickle, time
import sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from tilib import padd, pmul, pneg
SMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 125
u, x = sp.symbols('u x')
TH = pickle.load(open(os.path.join(HERE, 'ti2_theta.pkl'), 'rb'))
def poly_u(p):
    lo = min(p); return sp.Poly({(k - lo,): v for k, v in p.items()}, u)
def to_x(f):
    """reciprocal poly f(u) of even degree 2d -> g(x) with f(u)/u^d = g(u+1/u)"""
    c = f.all_coeffs()[::-1]; n = len(c) - 1; assert n % 2 == 0 and c == c[::-1]; d = n // 2
    V = [sp.Integer(2), x]
    for k in range(2, d + 1): V.append(sp.expand(x*V[-1] - V[-2]))
    g = c[d] + sum(c[d + k]*V[k] for k in range(1, d + 1))
    return sp.Poly(sp.expand(g), x)
def circle(p):
    """returns (cyclo dict n->mult, list of (deg, mult, #circle roots) for non-cyclo factors, sign changes on (0,pi))"""
    f = poly_u(p); c, L = f.factor_list(); cyc = {}; non = []; sc = 0
    for g, e in L:
        if g.degree() == 1 and g.all_coeffs() == [1, 0]: continue
        if g.is_cyclotomic:
            # identify n
            for n in range(1, 2000):
                if sp.totient(n) == g.degree() and sp.Poly(sp.cyclotomic_poly(n, u), u) == g: break
            cyc[n] = cyc.get(n, 0) + e
            if n >= 3 and e % 2: sc += int(sp.totient(n)) // 2
            continue
        co = g.all_coeffs()
        if co != co[::-1] and co != [-a for a in co[::-1]]: non.append((g.degree(), e, 0)); continue
        if g.degree() % 2: non.append((g.degree(), e, 0)); continue
        h = to_x(g); r = h.count_roots(-2, 2)
        non.append((g.degree(), e, 2*r))
        if e % 2: sc += r
    return cyc, non, sc
D2 = {2: 1, 0: -2, -2: 1}; N6 = {2: 1, 0: -1, -2: 1}
rows = [x_.rstrip('\n').split('\t') for x_ in open(os.path.join(HERE, '../X/scan_all.tsv'))][1:]
fo = open(os.path.join(HERE, 'ti3_circle.tsv'), 'w'); ft = open(os.path.join(HERE, 'ti3_twins.tsv'), 'w')
hdr = 'm\tword\tstatus\treason\tdegTheta\tcycTheta\tnonTheta(deg,mult,ncirc)\ttau1\ttau2\tcycF\tnonF\ttau3\ttau3p\ttau4\n'
fo.write(hdr); ft.write(hdr)
REA = {}
for l in open(os.path.join(HERE, '../../10-first-seeds/classes.tsv')):
    if l.startswith('#') or l.startswith('a-b'): continue
    a = l.rstrip('\n').split('\t'); REA[tuple(map(int, a[1].split()))] = (a[3] if len(a) > 3 else '').split(' ')[0]
z = sp.exp(sp.I*sp.pi/3)
t0 = time.time(); n = 0
for r in rows:
    w = tuple(map(int, r[1].split()))
    if sum(w) > SMAX: continue
    th = TH[w]; F = padd(pmul(N6, th), pneg(D2))
    cT, nT, scT = circle(th); cF, nF, scF = circle(F)
    tau1 = sum(k for _, _, k in nT); tau3p = sum(k for _, _, k in nF)
    tau3 = tau3p + sum(int(sp.totient(nn)) for nn in cF)
    t4 = sp.nsimplify(sp.expand_complex(sum(v*z**k for k, v in th.items())).simplify())
    line = '%s\t%s\t%s\t%s\t%d\t%s\t%s\t%d\t%d\t%s\t%s\t%d\t%d\t%s\n' % (r[0], r[1], r[2], REA.get(w, ''), max(th) - min(th),
        dict(sorted(cT.items())), nT, tau1, scT, dict(sorted(cF.items())), nF, tau3, tau3p, t4)
    (ft if r[2] == 'OPEN' else fo).write(line); n += 1
    if n % 100 == 0: print(n, '%.0fs' % (time.time() - t0), flush=True); fo.flush()
print('done', n, '%.0fs' % (time.time() - t0))
