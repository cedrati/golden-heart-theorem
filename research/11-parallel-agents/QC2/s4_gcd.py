"""S4 (tache B1) : d'ou vient le 240 ?
(a) Recensement des 1309 classes (table de l'agent X, X/scan_all.tsv : pgcd de d2 sur 200 points admissibles par classe) :
    valeurs du pgcd, valuations 2, 3, 5, 7 ; regles simples (m impair, 5 | m) ; statut.
(b) Classes de m = 28 de type de Smith (2,392) dont QC4 donne Q_cl (QC/qc4_allclasses.txt) :
    K := Y^2 H(z/Y) = 70 zY (mod 240) sur X (calcule, s2_invariant (b)) ; donc d2 = (70 zY + Q_cl)(z,Y) mod 240 ;
    pgcd 'local' predit g_loc = pgcd(240, valeurs de 70 zY + Q_cl sur X mod 240), compare au pgcd reel (points Y < 60),
    et pgcd par orbite t = zY mod 7."""
import os, re
from collections import Counter, defaultdict
from qc2lib import *
def v(n, p):
    k = 0
    while n and n % p == 0: n //= p; k += 1
    return k
rows = [l.rstrip('\n').split('\t') for l in open(os.path.join(HERE, '..', 'X', 'scan_all.tsv'))][1:]
gs = Counter(int(r[4]) for r in rows)
print('(a) 1309 classes : pgcd des d2 -> nombre de classes :', sorted(gs.items()))
print('    par statut :', {s: sorted(Counter(int(r[4]) for r in rows if r[2] == s).items()) for s in ('GIVES', 'NONE', 'OPEN')})
nz = [r for r in rows if int(r[4])]
print('    v3(pgcd) = 1 pour toutes les classes de pgcd non nul :', all(v(int(r[4]), 3) == 1 for r in nz))
print('    v7(pgcd) = 0 partout :', all(v(int(r[4]), 7) == 0 for r in nz), '; v5 <= 1 :', all(v(int(r[4]), 5) <= 1 for r in nz),
      '; v2 dans', sorted({v(int(r[4]), 2) for r in nz}))
print('    pgcd divise 480 = 2*240 :', all(480 % int(r[4]) == 0 for r in nz), '; divise 240 :', Counter(240 % int(r[4]) == 0 for r in nz))
odd = [r for r in nz if int(r[0]) % 2]
print('    m impair -> pgcd dans', sorted({int(r[4]) for r in odd}), '(%d classes)' % len(odd))
m5 = [r for r in nz if int(r[0]) % 5 == 0]
print('    5 | m -> pgcd dans', sorted({int(r[4]) for r in m5}), '(%d classes) ; 5 ne divise jamais le pgcd quand 5 | m :' % len(m5), all(int(r[4]) % 5 for r in m5))
print('    m = 28 :', sorted(Counter(int(r[4]) for r in rows if r[0] == '28').items()))
# (b)
pts = [(z, Y) for Y in range(1, 60) for z in range(-3*Y, 3*Y+1) if inX(z, Y)]
K = {p: int(Y2H(*p)) for p in pts}
print('\n(b) controle : K = 70 zY mod 240 sur %d points de X :' % len(pts), all((K[p] - 70*p[0]*p[1]) % 240 == 0 for p in pts))
cls = []
for line in open(os.path.join(HERE, '..', 'QC', 'qc4_allclasses.txt')):
    mm = re.match(r'(\(.*?\))\s+(GIVES|NONE|OPEN)\s+somme \S+ Q=(\(.*?\))', line)
    if mm: cls.append((eval(mm.group(1)), mm.group(2), eval(mm.group(3))))
res = Counter(); agree = 0
loc_pts = [(z, Y) for z in range(240) for Y in range(240) if gcd(z*Y, 30) == 1 and gcd(z*Y, 7) == 1 and z % 2 and Y % 2][:4000]
for w, st, Q in cls:
    gl = 240
    for z, Y in loc_pts: gl = gcd(gl, (70*z*Y + ev(Q, (z, Y))) % 240)
    # pgcd reel, total et par orbite t
    g = 0; gt = defaultdict(int)
    for p in pts:
        d = K[p] + ev(Q, p); g = gcd(g, d); t = (p[0]*p[1]) % 7; gt[min(t, 7-t)] = gcd(gt[min(t, 7-t)], d)
    ok = gcd(g, 240) == gl; agree += ok
    res[(st, g)] += 1
    print('   %-30s %-5s Q mod 240 = %-15s pgcd local predit %3d ; pgcd reel %4d ; par t=+-1,2,3 : %s %s'
          % (w, st, tuple(x % 240 for x in Q), gl, g, [gt[1], gt[2], gt[3]], '' if ok else '<-- DESACCORD'))
print('   accord (partie {2,3,5} du pgcd reel) = pgcd local predit : %d / %d' % (agree, len(cls)))
print('   (statut, pgcd) :', sorted(res.items()))
