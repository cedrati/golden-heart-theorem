"""Test sur les 1309 classes de la conjonction (pas de sommet admissible dans la bande) & (pgcd d2 = 240) & (d2/240 mod 7 restreint)."""
import collections
from common import *
from table import strip_info
rows = [l.rstrip('\n').split('\t') for l in list(open('scan_all.tsv'))[1:]]
C = collections.Counter(); lst = []
for r in rows:
    g240 = r[4] == '240'; r7 = len(r[7].split(',')) < 7
    if not (g240 and r7): C[(r[2], 'non(g240&r7)')] += 1; continue
    w = tuple(map(int, r[1].split())); E = Eof(w); m = mval(E)
    _, nv, nadm = strip_info(E, m)
    C[(r[2], 'g240&r7&adm0' if nadm == 0 else 'g240&r7&adm>0')] += 1
    if nadm == 0: lst.append((r[0], r[1], r[2], r[7]))
for k, v in sorted(C.items()): print(k, v)
for x in lst: print(x)
