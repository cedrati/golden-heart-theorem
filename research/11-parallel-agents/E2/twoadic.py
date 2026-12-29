"""2-adic invariants of the neutral classes (E = I mod 2) against status. Input census.pkl.
Invariants (conjugation invariant): v2(m), k = v2(content of E-I), char poly of (E-I)/2^k mod 2,
v2 of gcd(d2) over the 40 points, set of d2/2^v mod 8, E mod 4 up to conjugacy.
Run: python3 twoadic.py"""
import os, pickle, math, itertools
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
R = pickle.load(open(os.path.join(HERE, 'census.pkl'), 'rb'))
def v2(x):
    if x == 0: return 99
    k = 0
    while x % 2 == 0: x //= 2; k += 1
    return k
def conjclass(E, N):
    G = [g for g in itertools.product(range(N), repeat=4) if (g[0]*g[3]-g[1]*g[2]) % N in (1, N-1) and math.gcd(g[0]*g[3]-g[1]*g[2], N) == 1]
    def mul(A, B): return tuple((A[2*i]*B[j]+A[2*i+1]*B[2+j]) % N for i in (0, 1) for j in (0, 1))
    def inv(g):
        d = (g[0]*g[3]-g[1]*g[2]) % N; di = pow(d, -1, N)
        return tuple((x*di) % N for x in (g[3], -g[1], -g[2], g[0]))
    e = tuple(x % N for x in E)
    return min(mul(mul(g, e), inv(g)) for g in G)
cache = {}
def cc(E, N):
    k = (tuple(x % N for x in E), N)
    if k not in cache: cache[k] = conjclass(E, N)
    return cache[k]
rows = []
for r in R:
    E = r['E']; m = r['m']; A = (E[0]-1, E[1], E[2], E[3]-1)
    k = v2(math.gcd(*A)); B = [x >> k for x in A]
    cp = ((B[0]+B[3]) % 2, (B[0]*B[3]-B[1]*B[2]) % 2)
    ds = [v for _, _, v in r['pts']]; g = 0
    for v in ds: g = math.gcd(g, v)
    rows.append(dict(r, k=k, cp=cp, v2m=v2(m), v2g=v2(g), g=g, c4=cc(E, 4), c8=cc(E, 8),
                     odd8=tuple(sorted(set((v >> v2(g)) % 8 for v in ds if v)))))
def tab(name, key, sel):
    T = defaultdict(Counter)
    for x in rows:
        if sel(x): T[key(x)][x['st']] += 1
    print('==', name)
    for kk in sorted(T, key=str): print('  ', kk, dict(T[kk]))
neutral = lambda x: x['typ'] == 'id'
tab('neutral: v2(m)', lambda x: x['v2m'], neutral)
tab('neutral: k = v2(content(E-I))', lambda x: x['k'], neutral)
tab('neutral: (k, charpoly of (E-I)/2^k mod 2)', lambda x: (x['k'], x['cp']), neutral)
tab('neutral: E mod 4 up to GL2 conjugacy', lambda x: x['c4'], neutral)
tab('neutral: E mod 8 up to GL2 conjugacy', lambda x: x['c8'], neutral)
tab('neutral: v2(gcd d2 over 40 pts)', lambda x: x['v2g'], neutral)
tab('neutral: (v2m, v2g)', lambda x: (x['v2m'], x['v2g']), neutral)
tab('ord3: v2(gcd d2)', lambda x: x['v2g'], lambda x: x['typ'] == 'ord3')
tab('inv: v2(m)', lambda x: x['v2m'], lambda x: x['typ'] == 'inv')
for x in rows:
    if x['st'] == 'OPEN':
        print('OPEN', x['w'], 'm', x['m'], 'k', x['k'], 'cp', x['cp'], 'v2m', x['v2m'], 'gcd d2', x['g'], 'c4', x['c4'], 'c8', x['c8'], 'odd8', x['odd8'])
pickle.dump(rows, open(os.path.join(HERE, 'twoadic.pkl'), 'wb'))
