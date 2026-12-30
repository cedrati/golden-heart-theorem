"""QC4 : pour TOUTES les classes de m = 28 de contenu 2 (type de Smith (2,392)) du recensement F/f1_census.tsv :
V par la methode de MF/t5 (smith2), Q_cl ajuste sur 3 points (d2 - Y^2 H) et teste sur les autres (exact),
puis orbite affine de Q_cl mod 32 et mod 49 (generateurs de QC2).  Statut GIVES/NONE/OPEN du recensement.
Question : l'invariant mod 32 (ou 49) qui separe les jumelles des 4 fertiles de QC2 separe-t-il GIVES de OPEN en general ?"""
import sys, random
from collections import defaultdict
from qclib import *
sys.path.insert(0, '../MF')
import importlib.util
spec = importlib.util.spec_from_file_location('t5src', '../MF/t5_universal.py')
src = open('../MF/t5_universal.py').read().split('random.seed(2)')[0]
ns = {}; 
import os; cwd = os.getcwd(); os.chdir('../MF'); exec(src, ns); os.chdir(cwd)
smith2 = ns['smith2']
from qc2_orbits import orbit, gens
G = gens(11)
rows = []
for line in open('../F/f1_census.tsv'):
    p = line.rstrip('\n').split('\t')
    if p[0] != '28': continue
    rows.append((eval(p[1]), p[2], int(p[3])))
res = defaultdict(list); out = []
for w, st, cont in rows:
    if cont != 2: continue
    cl = MF.setup(w); A = cl['A']
    try: U, D, V = smith2([[A[0], A[1]], [A[2], A[3]]])
    except Exception as e: out.append('%s %s : smith2 echoue' % (w, st)); continue
    Vt = (V[0][0], V[0][1], V[1][0], V[1][1])
    pts = []
    for N in range(1, 40):
        for e in range(-2*N, 2*N):
            f = (e, N)
            if gcd(e, N) == 1 and MF.admissible(cl, f) and MF.app(A, f)[1] != 0:
                y1, Y = MF.app(Vt, f)
                if Y == 0: continue
                z = y1//14; pts.append((z, Y, MF.d2(cl, f) - Y2H(z, Y)))
    from sympy import Matrix
    M3 = Matrix([[z*z, z*Y, Y*Y] for z, Y, _ in pts[:3]])
    sol = M3.LUsolve(Matrix([r for _, _, r in pts[:3]]))
    Q = tuple(Fr(int(s.p), int(s.q)) for s in sol)
    bad = sum(1 for z, Y, r in pts if ev(Q, (z, Y)) != r)
    if bad or any(x.denominator != 1 for x in Q):
        out.append('%s %s : Q non entier ou echecs %d' % (w, st, bad)); continue
    Q = tuple(int(x) for x in Q)
    o32 = min(orbit(Q, 32, G, False)); o49 = min(orbit(Q, 49, G, False))
    s = sum(w) % 2
    res[(o32,)].append((st, w)); res[('49', o49)].append((st, w))
    out.append('%-32s %-5s somme %s Q=%s pts %d echecs %d  rep32=%s rep49=%s' % (w, st, 'paire' if s == 0 else 'impaire', Q, len(pts), bad, o32, o49))
print('\n'.join(out))
print('\n--- regroupement par orbite affine mod 32 ---')
for k, v in res.items():
    if k[0] == '49': continue
    c = defaultdict(int)
    for st, w in v: c[st] += 1
    print(k[0], dict(c), [w for st, w in v if st != 'NONE'])
print('\n--- regroupement par orbite affine mod 49 ---')
for k, v in res.items():
    if k[0] != '49': continue
    c = defaultdict(int)
    for st, w in v: c[st] += 1
    print(k[1], dict(c), [w for st, w in v if st != 'NONE'])
