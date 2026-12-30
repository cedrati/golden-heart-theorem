"""GAP3 : niveaux k = d2/u (u = pgcd de l'orbite : 1680 ou 240/336...) par classe/orbite, avec multiplicite, premier n,
signe (s = d2*signe(n)), et croissance du nombre de niveaux.  Jumelles : S2 (complet, n <= 1e11, verifie par gap2_check) ;
autres : gap2_<classe>_1e9.json (complet, n <= 1e9)."""
import json, math
from collections import defaultdict
def orbit_data(c):
    if c == 'twins11':
        P = []
        for l in open('../S2/small_1-9-11-2-2_100000000000.txt'):
            n, Y, d = map(int, l.split()); t = min(n % 7, 7 - n % 7); P.append((n, d, t))
        # S2 : n mod 7 = +-2 <-> orbite zY = +-2 (verifie : d2/240 = 0 mod 7 exactement pour ces n)
        return P, 1e11
    J = json.load(open('gap2_%s_1000000000.json' % c))
    return [(abs(n), d*(1 if n > 0 else -1), min((z*Y) % 7, 7 - (z*Y) % 7)) for z, Y, n, d in J['pts']], 1e9
for c in ['twins11', 'twins', 'witness', 'c1835', 'c1538', 'cousin', 'mirror']:
    P, N = orbit_data(c)
    byt = defaultdict(list)
    for n, s, t in P: byt[t].append((n, s))
    for t in sorted(byt):
        L = byt[t]; g = 0
        for n, s in L: g = math.gcd(g, s)
        u = 1680 if all(s % 1680 == 0 for n, s in L) else g
        lev = defaultdict(list)
        for n, s in L:
            if abs(s) <= 300*1680: lev[s//u].append(n)
        ks = sorted(set(abs(k) for k in lev))
        K = 300*1680//u
        print('== %s orbite t=+-%d : unite %d, %d niveaux distincts |k| <= %d (densite %.3f)' % (c, t, u, len(ks), K, len(ks)/(K+1)))
        line = []
        for k in ks[:25]:
            p = lev.get(k, []); m_ = lev.get(-k, [])
            first = min(p + m_)
            line.append('%d[+%d/-%d, n0=%d]' % (k, len(p), len(m_), first))
        print('   ', ' '.join(line))
        # premiere apparition : nombre de niveaux |k|<=K deja vus pour n <= 10^j
        fo = {}
        for k in ks: fo[k] = min(lev.get(k, []) + lev.get(-k, []))
        print('    niveaux deja presents a n <= 10^j :', ' '.join('%d:%d' % (j, sum(1 for k in ks if fo[k] <= 10**j)) for j in range(2, int(math.log10(N)) + 1)))
        small = [k for k in ks if k <= 40]
        print('    niveaux <= 40 deja presents a n <= 10^j :', ' '.join('%d:%d' % (j, sum(1 for k in small if fo[k] <= 10**j)) for j in range(2, int(math.log10(N)) + 1)), ' (total %d)' % len(small))
