"""Statistics of d2(c) for the open class (1,9,11,2,2): all admissible c with denominator N <= 1000.
Input: vals_1_9_11_2_2_1000.pkl (made by the agent's d2 programs), a pair (gcd, list of (d2, e, N, c')).
Run: python3 d2_floor.py"""
import pickle, os
from collections import Counter
g, V = pickle.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'vals_1_9_11_2_2_1000.pkl'), 'rb'))
print('values:', len(V), ' gcd:', g, ' all divisible by 240:', all(d % 240 == 0 for d, *_ in V))
k = Counter(abs(d) // 240 for d, *_ in V)
print('smallest values of |d2|/240 (value, count):', sorted(k.items())[:12])
print('d2/240 mod 7 (residue, count):', sorted(Counter((d // 240) % 7 for d, *_ in V).items()))
small = sorted(V, key=lambda t: abs(t[0]))[:10]
print('c with |d2| = 1680:', [(d, '%d/%d' % (e, N)) for d, e, N, _ in small if abs(d) == 1680])
for lo, hi in ((1, 100), (100, 300), (300, 600), (600, 1001)):
    S = [abs(d) / N for d, e, N, _ in V if lo <= N < hi]
    print('N in [%d,%d): min |d2|/N = %.2f' % (lo, hi, min(S)))
