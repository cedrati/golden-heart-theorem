"""Pour les 1309 classes : pgcd des d2 sur ~NV points admissibles, residus de d2/pgcd mod p (p = 5,7,11,13),
nombre de valeurs. Sortie scan_all.tsv. (d2 par ../O/fastd2.py)"""
import sys, os, math, random
from common import *
BASE = os.path.join(HERE, '../../10-first-seeds/classes.tsv')
rows = [x.rstrip('\n').split('\t') for x in open(BASE) if not x.startswith('#')][1:]
NV = int(sys.argv[1]) if len(sys.argv) > 1 else 200
PR = (3, 5, 7, 11, 13)
out = open(os.path.join(HERE, 'scan_all.tsv'), 'w')
out.write('m\tword\tstatus\tnvals\tgcd\t' + '\t'.join('res%d' % p for p in PR) + '\n')
random.seed(0)
for r in rows:
    m0 = int(r[0]); w = tuple(map(int, r[1].split())); st = r[2]
    E = Eof(w); m = mval(E); d = D2(E, m)
    A = (E[0]-1, E[1], E[2], E[3]-1)
    ker = [(e, N) for e in range(m) for N in range(m) if (A[0]*e+A[1]*N) % m == 0 and (A[2]*e+A[3]*N) % m == 0]
    vals = []; seen = set(); tries = 0
    while len(vals) < NV and tries < 50*NV:
        tries += 1
        e0, N0 = random.choice(ker); R = 6
        e = e0 + m*random.randint(-R*3, R*3); N = N0 + m*random.randint(0, R*3)
        if N <= 0 or (e, N) in seen: continue
        seen.add((e, N))
        if adm(E, m, e, N): vals.append(d(e, N))
    g = 0
    for v in vals: g = math.gcd(g, v)
    res = []
    for p in PR:
        res.append(','.join(map(str, sorted(set((v//g) % p for v in vals)))) if g else '-')
    out.write('%d\t%s\t%s\t%d\t%d\t%s\n' % (m, r[1], st, len(vals), g, '\t'.join(res)))
    out.flush()
