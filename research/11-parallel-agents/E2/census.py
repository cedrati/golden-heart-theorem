"""Census check: for every class of classes.tsv, the first NPTS admissible c (by N, then e),
d2 via O/fastd2.py; record type of E mod 2, d2 mod 4, 2-adic data.
Output: census.pkl  (list of dicts).  Run: python3 census.py [NPTS]"""
import sys, os, math, pickle
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../O')); sys.path.insert(0, os.path.join(HERE, '../C'))
from fastd2 import D2
from lib import Eof, cprime, readtsv, BASE
NPTS = int(sys.argv[1]) if len(sys.argv) > 1 else 40
def typ(E):
    e = tuple(x % 2 for x in E)
    if e == (1, 0, 0, 1): return 'id'
    if (e[0]+e[3]) % 2 == 0: return 'inv'
    return 'ord3'
out = []
for row in readtsv(BASE + 'classes.tsv'):
    m = int(row[0]); w = list(map(int, row[1].split())); st = row[2]
    E = Eof(w); assert E[0]*E[3]-E[1]*E[2] == -1 and E[0]+E[3] == -m*m
    d = D2(E, m); pts = []
    N = 0
    while len(pts) < NPTS:
        for e in range(0, max(N, 1) if N else 2):
            if N == 0 and e != 1: continue
            if math.gcd(e, N) != 1: continue
            if cprime(E, m, e, N) is None: continue
            pts.append((e, N, d(e, N)))
            if len(pts) >= NPTS: break
        N += 1
        if N > 5000: break
    out.append(dict(m=m, w=w, st=st, E=E, typ=typ(E), sum=sum(w), pts=pts))
pickle.dump(out, open(os.path.join(HERE, 'census.pkl'), 'wb'))
from collections import Counter
C = Counter(); bad = []
for r in out:
    for e, N, v in r['pts']:
        C[(r['typ'], v % 4)] += 1
        if r['typ'] == 'inv' and v % 2 == 0: bad.append((r['w'], e, N, v))
        if r['typ'] != 'inv' and v % 4: bad.append((r['w'], e, N, v))
print('classes per type', Counter((r['typ'], r['sum'] % 2, r['m'] % 2) for r in out))
print('min points per class', min(len(r['pts']) for r in out))
print('(type, d2 mod 4) counts', sorted(C.items()))
print('violations', len(bad), bad[:5])
