"""GAP1 : niveaux k = d2/1680 (et d2/240) par classe et par orbite, a partir des fichiers S2 small_* (|d2| < 480000).
Orbite identifiee par n mod 7 (loi LV : d2/240 mod 7 fonction de n mod 7)."""
import sys
from collections import Counter, defaultdict
S2 = '../S2/'
FILES = {'jum': 'small_1-9-11-2-2_100000000000.txt', 'tem': 'small_1-1-1-2-1-2-1-2-6_1000000000.txt',
         'c1483': 'small_1-4-8-3-5_1000000000.txt', 'cous': 'small_2-2-5-5-5_1000000000.txt',
         'c127': 'small_1-27-27_1000000000.txt'}
def load(name, Nmax=None):
    L = [tuple(map(int, l.split())) for l in open(S2 + FILES[name]) if l.strip()]
    if Nmax: L = [x for x in L if x[0] <= Nmax]
    return L
if __name__ == '__main__':
    for name in FILES:
        for Nmax in ([10**9, 10**11] if name == 'jum' else [10**9]):
            L = load(name, Nmax)
            byr = defaultdict(list)
            for n, Y, d in L: byr[min(n % 7, 7 - n % 7)].append(d)
            print('== %s  n <= %.0e : %d couples (|d2|<480000)' % (name, Nmax, len(L)))
            for r in sorted(byr):
                v = byr[r]; from math import gcd
                g = 0
                for d in v: g = gcd(g, d)
                u = 1680 if all(d % 1680 == 0 for d in v) else 240
                c = Counter(abs(d)//u for d in v)
                ks = sorted(c)
                print('  n=+-%d mod 7 : %5d couples, pgcd %d, unite %d, |k| <= 40 : %s' % (r, len(v), g, u,
                      ' '.join('%d(%d)' % (k, c[k]) for k in ks if k <= 40)))
                miss = [k for k in range(0, 41) if k not in c and (u == 1680 or k % 7 in {d//u % 7 for d in v} | {(-d//u) % 7 for d in v})]
                print('      absents (<=40, compatibles mod 7 si unite 240) : %s' % miss)
