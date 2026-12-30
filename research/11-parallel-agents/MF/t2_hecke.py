"""T2 : groupe Gamma' (indice, generateurs de Schreier, pointes, largeurs), vecteur de bord de C~,
et test de Hecke exact : existe-t-il lambda, Q avec T_p C~ - lambda C~ = delta Q sur les generateurs ?
Si oui avec lambda = valeur propre d'Eisenstein de niveau 1, la composante cuspidale de [C~] est nulle
(Deligne : |a_p| <= 2 p^{3/2} < 1 + p^3)."""
import sys, time
from fractions import Fraction as Fr
from math import gcd
from mflib import *

WORD = tuple(int(x) for x in sys.argv[1].split(',')) if len(sys.argv) > 1 else (1, 9, 11, 2, 2)
cl = setup(WORD)
m = cl['m']; A = cl['A']; R = cl['R']
print('mot', WORD, 'E =', cl['E'], 'm =', m)

def solve(rows, rhs):
    """systeme lineaire exact (Fractions), renvoie (solution particuliere ou None, rang)"""
    n = len(rows[0]); M = [list(r)+[b] for r, b in zip(rows, rhs)]
    piv = []; r = 0
    for c in range(n):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; pv = M[r][c]; M[r] = [x/pv for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                k = M[i][c]; M[i] = [x-k*y for x, y in zip(M[i], M[r])]
        piv.append(c); r += 1
    for i in range(r, len(M)):
        if M[i][n] != 0: return None, r
    x = [Fr(0)]*n
    for i, c in enumerate(piv): x[c] = M[i][n]
    return x, r

# ---------- cosets de Gamma' dans SL2(Z) ----------
# invariant : premiere ligne de (R g) "denominateurs" -> on utilise le test d'appartenance direct
def same_coset(g, h): return inGammaR(cl, mul(g, tuple(int(x) for x in inv(h))))
def key(g):
    # invariant exact : R g R^{-1}... on prend la classe de la premiere colonne de g^{-1} sous Gamma' : test direct
    return None
reps = [(1, 0, 0, 1)]; todo = [(1, 0, 0, 1)]; trans = {}
t0 = time.time()
def find(g):
    for i, h in enumerate(reps):
        if same_coset(g, h): return i
    return None
while todo:
    g = todo.pop()
    i = reps.index(g)
    for sname, s in (('S', S), ('T', Tq(1))):
        h = mul(g, s); j = find(h)
        if j is None: reps.append(h); todo.append(h); j = len(reps)-1
        trans[(i, sname)] = j
print("indice [SL2(Z):Gamma'] =", len(reps), '(%.1fs)' % (time.time()-t0))
# generateurs de Schreier : g_i s g_{j}^{-1}
gens = []
for (i, sname), j in trans.items():
    s = S if sname == 'S' else Tq(1)
    x = mul(mul(reps[i], s), tuple(int(y) for y in inv(reps[j])))
    assert inGammaR(cl, x)
    if x not in ((1, 0, 0, 1), (-1, 0, 0, -1)): gens.append(x)
gens = list(dict.fromkeys(gens))
print('generateurs de Schreier non triviaux :', len(gens))

# ---------- pointes ----------
seen = set(); cusps = []
for i in range(len(reps)):
    if i in seen: continue
    orb = [i]; j = trans[(i, 'T')]
    while j != i: orb.append(j); j = trans[(j, 'T')]
    seen.update(orb)
    g = reps[i]; w = len(orb)
    cusps.append((g, w))
print('nombre de pointes :', len(cusps), ' somme des largeurs :', sum(w for _, w in cusps))
print('\npointe s = g.oo | largeur w | admissible | bord de P|Gamma\' (=w) | bord de P^R (=lambda^2 w\') | bord de C~ = m(bR - w)')
bvec = []
for g, w in cusps:
    f = (g[0], g[2]); Ps = mul(mul(g, Tq(w)), tuple(int(x) for x in inv(g)))
    assert inGammaR(cl, Ps)
    b1 = ev(P(Ps), f); bR = ev(act(P(conjR(cl, Ps)), R), f); bC = ev(Ctilde(cl, Ps), f)
    assert bC == m*(bR-b1)
    Rf = app(R, f); lam = gcd(Rf[0].numerator*Rf[1].denominator, Rf[1].numerator*Rf[0].denominator)
    s = Fr(f[0], f[1]) if f[1] else 'oo'
    print('%-10s | %3d | %-5s | %s | %s | %s' % (s, w, admissible(cl, f), b1, bR, bC))
    bvec.append(bC)

# ---------- d2 par classe de pointe admissible ----------
cusp_of = {}
for ci, (g, w) in enumerate(cusps):
    i = find(g); j = i
    while True:
        cusp_of[j] = ci; j = trans[(j, 'T')]
        if j == i: break
from collections import defaultdict
byc = defaultdict(list)
for N in range(1, 120):
    for e in range(-N, 2*N):
        if gcd(e, N) == 1 and admissible(cl, (e, N)) and app(A, (e, N))[1] != 0:
            byc[cusp_of[find(gof((e, N)))]].append((abs(d2(cl, (e, N))), Fr(e, N)))
print('\nclasses de pointes admissibles de Gamma\' (N<120) : indice -> nb de points, min |d2| (point)')
for ci in sorted(byc):
    v = sorted(byc[ci]); print('  pointe %d (%s) : %d points, min |d2| = %s en c = %s' % (ci, Fr(cusps[ci][0][0], cusps[ci][0][2]) if cusps[ci][0][2] else 'oo', len(v), v[0][0], v[0][1]))

# ---------- Hecke ----------
V = None
def hecke_reps(p):
    """representants de Gamma' alpha Gamma' (alpha = R-compatible de det p) : on cherche parmi les
    p+1 matrices de Hermite x conjuguees ; on garde un systeme stable"""
    # Gamma' = V^{-1} Gamma^0(196) V pour les jumelles ; generique : on prend les matrices de Hermite
    # (a b; 0 d), ad = p, conjuguees par un element fixe, et on verifie la stabilite
    H = [(1, b, 0, p) for b in range(p)] + [(p, 0, 0, 1)]
    return H
def in_Gp(x):
    return all(Fr(y).denominator == 1 for y in x) and inGammaR(cl, tuple(int(y) for y in x))
def find_reps(p):
    # on cherche un conjugue c^{-1} H c (c dans SL2(Z)) tel que pour tout gamma de gens, alpha_i gamma = gamma_i alpha_j
    import itertools
    for c in reps:
        ci = tuple(int(x) for x in inv(c))
        al = [mul(mul(ci, h), c) for h in hecke_reps(p)]
        ok = True
        for gam in gens[:40] + [S, Tq(1)] if False else gens[:40]:
            for a in al:
                ag = mul(a, gam)
                if sum(1 for b in al if in_Gp(mul(ag, inv(b)))) != 1: ok = False; break
            if not ok: break
        if ok:
            # verifier que les al sont dans des cosets distincts et que R al R^{-1} est entier
            if all(all(Fr(x).denominator == 1 for x in mul(mul(R, a), inv(R))) for a in al):
                return al
    return None

def Tcoc(coc, al, gam):
    tot = ZERO
    for a in al:
        ag = mul(a, gam)
        js = [b for b in al if in_Gp(mul(ag, inv(b)))]
        assert len(js) == 1
        b = js[0]; gi = tuple(int(x) for x in mul(ag, inv(b)))
        tot = add(tot, act(coc(gi), b))
    return tot

def eigentest(coc, al, gens, label):
    rows = []; rhs = []
    for gam in gens:
        tc = Tcoc(coc, al, gam); c = coc(gam)
        # tc - lam c = Q|gam - Q   -> inconnues (lam, Q0, Q1, Q2)
        basis = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
        dq = [sub(act(b, gam), b) for b in basis]
        for k in range(3):
            rows.append([c[k]] + [dq[l][k] for l in range(3)]); rhs.append(tc[k])
    x, r = solve(rows, rhs)
    print('  %-28s rang %d, solution %s' % (label, r, None if x is None else 'lambda = %s' % x[0]))
    return x

def cob_test(coc, gens, label):
    rows = []; rhs = []
    for gam in gens:
        c = coc(gam); basis = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
        dq = [sub(act(b, gam), b) for b in basis]
        for k in range(3): rows.append([dq[l][k] for l in range(3)]); rhs.append(c[k])
    x, r = solve(rows, rhs)
    print('  %-28s cobord ? %s' % (label, 'OUI' if x is not None else 'non'))

print('\nclasses non nulles ?')
cocC = lambda g: Ctilde(cl, g)
cocP = lambda g: P(g)
cocPR = lambda g: act(P(conjR(cl, g)), R)
cob_test(cocC, gens, "C~ sur Gamma'")
cob_test(cocP, gens, "P|Gamma'")
cob_test(cocPR, gens, "P^R")
cob_test(lambda g: sub(cocPR(g), cocP(g)), gens, "P^R - P")

print('\nniveau 1 : generateurs S, T')
for p in (2, 3, 5, 7, 11, 13):
    al = [(1, b, 0, p) for b in range(p)] + [(p, 0, 0, 1)]
    def in_SL(x): return all(Fr(y).denominator == 1 for y in x)
    def Tcoc1(gam):
        tot = ZERO
        for a in al:
            ag = mul(a, gam)
            js = [b for b in al if in_SL(mul(ag, inv(b)))]
            assert len(js) == 1
            b = js[0]; gi = tuple(int(x) for x in mul(ag, inv(b)))
            tot = add(tot, act(P(gi), b))
        return tot
    rows = []; rhs = []
    for gam in (S, Tq(1)):
        tc = Tcoc1(gam); c = P(gam); basis = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
        dq = [sub(act(b, gam), b) for b in basis]
        for k in range(3): rows.append([c[k]] + [dq[l][k] for l in range(3)]); rhs.append(tc[k])
    x, r = solve(rows, rhs)
    print('  p=%d : T_p [P] = %s [P]   (1+p^3 = %d, p(1+p^3)=%d)' % (p, x[0] if x else None, 1+p**3, p*(1+p**3)))

print("\nHecke sur Gamma' (p premier a 196)")
for p in (3, 5, 11):
    al = find_reps(p)
    if al is None: print('  p=%d : representants non trouves' % p); continue
    eigentest(cocC, al, gens, "T_%d sur C~" % p)
    eigentest(cocP, al, gens, "T_%d sur P|Gamma'" % p)
    eigentest(cocPR, al, gens, "T_%d sur P^R" % p)
