"""Can a congruence prove d2(c) != 0 for the open class (1,9,11,2,2)?  And what are the symmetries of the class?
Input: vals_1_9_11_2_2_1000.pkl (43,578 admissible c = e/N with N <= 1000, and d2(c)).
1. Residues of d2/240 modulo q: for which q is the residue 0 missing?
2. Centraliser of E = hW in GL2(Z) (the symmetries g with g^-1 h g~ = h): is E a proper power?
3. Sign of d2 inside / outside the two fixed points of E.
Run: python3 d2_congruences.py   Output: d2_congruences.txt"""
import os, math, pickle
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
g, V = pickle.load(open(os.path.join(HERE, 'vals_1_9_11_2_2_1000.pkl'), 'rb'))
D = [int(d)//240 for d, *_ in V]
print('1. residues of d2/240 (%d values)' % len(D))
for q in [2,3,4,5,7,8,9,11,13,16,25,27,49,343,14,21,28,35,56,98,168,840,1680]:
    C = Counter(x % q for x in D); miss = [r for r in range(q) if r not in C]
    print('  mod %4d: residue 0 %s; %d residues missing%s' % (q, 'occurs %d times' % C[0] if C[0] else 'NEVER', len(miss),
          (' ' + str(miss)) if 0 < len(miss) <= 8 else ''))
E = (-575, -232, -518, -209)
B = ((E[0]-E[3])//2, E[1]//2, E[2]//2)     # gcd of (E0-E3, E1, E2) is 2
print('2. matrices commuting with E: p I + q (E - E3 I)/2, det = p^2 + %d p q - %d q^2' % (B[0], B[1]*B[2]))
for q in range(1, 3):
    for s in (1, -1):
        Dd = (B[0]*q)**2 + 4*(B[1]*B[2]*q*q + s); r = math.isqrt(Dd) if Dd >= 0 else -1
        print('  q = %d, det %+d: %s' % (q, s, 'solution' if r >= 0 and r*r == Dd else 'none'))
print('  q = 1 has no solution and q = 2 gives +-E or +-E^-1.')
print('  Why this is enough: if F = p I + q B and F^k = +-E, then the B-coordinate of F^k is q times an integer')
print('  (a Lucas sequence in tr F and det F), and the B-coordinate of E is 2. So q divides 2, and q = +-1 is impossible')
print('  (the form is unchanged under (p, q) -> (-p, -q)). So F = +-E^(+-1): E is not a proper power, the symmetries are +-E^k.')
t = E[0]+E[3]; xs = sorted([((E[0]-E[3]) + s*math.sqrt(t*t+4))/(2*E[2]) for s in (1, -1)])
C = Counter(('inside' if xs[0] < e/N < xs[1] else 'outside', '+' if d > 0 else '-') for d, e, N, _ in V)
print('3. fixed points of E: %.6f, %.6f; signs of d2:' % tuple(xs), dict(C))
