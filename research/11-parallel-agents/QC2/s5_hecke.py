"""S5 (tache B2) : valeur propre de Hecke de [C~] pour des classes de m != 28.
On execute la premiere partie de MF/t2_hecke.py (non modifie : groupe Gamma', generateurs de Schreier, pointes),
puis un calcul de T_p avec un systeme COMPLET de representants de Gamma' \\ Delta_p,
Delta_p = {alpha entiere, det p, R alpha R^{-1} entiere}, obtenu en filtrant c*h (c : representants de Gamma'\\SL2(Z), h : Hermite de det p).
Test : T_p C~ - lambda C~ = cobord, inconnues (lambda, Q).  Usage : python3 s5_hecke.py 1,6,6  (p = 2, 3, 5, 7, 11, 13)"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); MFD = os.path.join(HERE, '..', 'MF')
sys.path.insert(0, MFD)
src = open(os.path.join(MFD, 't2_hecke.py')).read().split('# ---------- Hecke ----------')[0]
sys.argv = sys.argv[:2]
ns = {'__name__': '__main__'}
exec(compile(src, 't2_hecke_part1', 'exec'), ns)
from mflib import *
cl, reps, gens, solve, R = ns['cl'], ns['reps'], ns['gens'], ns['solve'], ns['R']
def in_Gp(x): return all(Fr(y).denominator == 1 for y in x) and inGammaR(cl, tuple(int(y) for y in x))
def delta_reps(p):
    al = []
    for c in reps:
        for h in [(1, b, 0, p) for b in range(p)] + [(p, 0, 0, 1)]:
            a = mul(c, h)
            if not all(Fr(x).denominator == 1 for x in mul(mul(R, a), inv(R))): continue
            if any(in_Gp(mul(a, inv(b))) for b in al): continue
            al.append(a)
    return al
def Tcoc(coc, al, gam):
    tot = ZERO
    for a in al:
        ag = mul(a, gam); js = [b for b in al if in_Gp(mul(ag, inv(b)))]
        assert len(js) == 1
        b = js[0]; gi = tuple(int(x) for x in mul(ag, inv(b)))
        tot = add(tot, act(coc(gi), b))
    return tot
def eigentest(coc, al, label):
    rows = []; rhs = []
    for gam in gens:
        tc = Tcoc(coc, al, gam); c = coc(gam)
        dq = [sub(act(b, gam), b) for b in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
        for k in range(3): rows.append([c[k]] + [dq[l][k] for l in range(3)]); rhs.append(tc[k])
    x, r = solve(rows, rhs)
    print('  %-22s rang %d, %s' % (label, r, 'pas de solution' if x is None else 'lambda = %s' % x[0])); sys.stdout.flush()
m = cl['m']; lev = None
for p in (2, 3, 5, 7, 11, 13):
    al = delta_reps(p)
    print('p=%d : %d representants de Gamma\'\\Delta_p (p+1 = %d) ; m = %d ; 1+p^3 = %d' % (p, len(al), p+1, m, 1+p**3))
    if len(al) != p+1: print('  (p divise le niveau : operateur non standard, saute)'); continue
    eigentest(lambda g: Ctilde(cl, g), al, 'T_%d sur C~' % p)
