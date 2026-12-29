"""Is |d2| constant along the orbits of E = hW? (open class (1,9,11,2,2)).
Input: vals_1_9_11_2_2_1000.pkl (pairs (d2, e, N, c') for admissible c = e/N, N <= 1000).
For 3,000 random admissible c, computes d2(E.c) with d2formula.py and compares it with d2(c).
Then groups the points where |d2| = 1680 into E-orbits.
Run: python3 d2_orbits.py   (about 1.5 minutes). Output: d2_orbits.txt"""
import os, math, pickle, random
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, 'd2formula.py')).read().split("w=(1,9,11,2,2); E=Eof(w)")[0])
w = (1, 9, 11, 2, 2); E = Eof(w); m = 28
Einv = (E[3], -E[1], -E[2], E[0])
g, V = pickle.load(open(os.path.join(HERE, 'vals_1_9_11_2_2_1000.pkl'), 'rb'))
A = (E[0]-1, E[1], E[2], E[3]-1)
def adm(e, N):
    p = A[0]*e+A[1]*N; q = A[2]*e+A[3]*N
    return p % m == 0 and q % m == 0 and math.gcd(p, q) == m
def act(M, e, N):
    a, b = M[0]*e+M[1]*N, M[2]*e+M[3]*N; k = math.gcd(a, b); a //= k; b //= k
    return (-a, -b) if b < 0 else (a, b)
random.seed(1); C = Counter()
for d, e, N, _ in random.sample(V, 3000):
    a, b = act(E, e, N); v = d2form(E, m, a, b)
    C[('E.c admissible' if adm(a, b) else 'E.c NOT admissible',
       'd2(E.c) = d2(c)' if v == d else 'd2(E.c) = -d2(c)' if v == -d else 'other')] += 1
print('E =', E)
for k, n in C.most_common(): print(n, k)
pts = sorted([(e, N) for d, e, N, _ in V if abs(d) == 1680], key=lambda t: t[1]); S = set(pts)
seen = set(); orb = []
for p in pts:
    if p in seen: continue
    o = [p]; seen.add(p)
    for M in (E, Einv):
        q = p
        for _ in range(4):
            q = act(M, *q)
            if q in S and q not in seen: o.append(q); seen.add(q)
    orb.append(o)
print(len(pts), 'points with |d2| = 1680 and N <= 1000, in', len(orb), 'E-orbits:')
for o in orb: print('  ', ', '.join('%d/%d' % q for q in o))
