"""S1 (tache A1) : orbites affines de Q_cl mod M pour M = 32, 49, 64, 98, 196, 224, 1568 (et 7, 16, 343, 128 en controle),
avec 3 jeux de generateurs independants (A : loi de QC, graine 101 ; B : autre loi, graine 202 ; C : autre loi sans T14/L14, graine 303)
et un test de cloture : 300 elements tires d'une 4e loi (graine 404) appliques a TOUTE l'orbite (ou a 2000 points tires si elle est grande).
Puis : quelles classes partagent une orbite ; controle CRT |orb_{ab}| = |orb_a| |orb_b|."""
import sys, time, random
from qc2lib import *
t0 = time.time()
GA, GB, GC = genset('A', 101), genset('B', 202), genset('C', 303)
GT = genset('T', 0)
rng = random.Random(404)
GX = [(g, tuple(int(x) for x in r_H(g))) for g in [rand_gamma2(rng, 500, 20000) for _ in range(300)]]
print('generateurs prets (%.0fs)' % (time.time()-t0))
Ms = [int(a) for a in sys.argv[1:]] or [7, 16, 32, 64, 128, 49, 343, 98, 196, 224, 1568]
size = {}
for M in Ms:
    orbs = {}
    for k in DATA:
        Q = Qint(k)
        oA, oB, oC = orbitM(Q, M, GA), orbitM(Q, M, GB), orbitM(Q, M, GC)
        assert oA == oB == oC, (M, k, len(oA), len(oB), len(oC))
        pts = list(oA) if len(oA) <= 2000 else random.Random(M).sample(sorted(oA), 2000)
        bad = sum(1 for q in pts for gr in GX if stepM(q, gr, M) not in oA)
        assert bad == 0, (M, k, bad)
        oT = orbitM(Q, M, GT)
        orbs[k] = oA; size[(M, k)] = len(oA)
        orbs[k + '_T'] = len(oT)
    groups = []
    for k in DATA:
        for gr in groups:
            if orbs[gr[0]] == orbs[k]: gr.append(k); break
        else: groups.append([k])
    sep = not any(set(g) & set(STER) and set(g) & set(FERT) for g in groups)
    print('M=%4d : tailles %s (sous <T14,L14,-I> seul : %s) ; 3 jeux identiques, cloture OK ; classes : %s ; jumelles separees des 4 fertiles : %s ; rep min jum = %s'
          % (M, [size[(M, k)] for k in DATA], [orbs[k+'_T'] for k in DATA], ' '.join('{%s}' % ','.join(g) for g in groups),
             'OUI' if sep else 'non', min(orbs['jum'])))
    sys.stdout.flush()
print('CRT : |orb_1568| = |orb_32| |orb_49| :', all(size[(1568, k)] == size[(32, k)]*size[(49, k)] for k in DATA) if (1568, 'jum') in size else '-')
print('total %.0fs' % (time.time()-t0))
