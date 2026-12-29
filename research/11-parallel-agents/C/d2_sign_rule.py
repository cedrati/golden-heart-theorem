"""Sign rule for d2 under E = hW (open class (1,9,11,2,2)).
d2form normalises the vector x = (e, N) so that N > 0. Write E.x = (X, Y) before normalisation.
Claim tested: d2(E.c) = +d2(c) when Y < 0 (the vector had to be flipped) and -d2(c) when Y > 0.
In other words, on vectors without normalisation, d2(E x) = det(E) d2(x) = -d2(x) and d2(-x) = -d2(x).
Input: vals_1_9_11_2_2_1000.pkl. Run: python3 d2_sign_rule.py (about 1 minute). Output: d2_sign_rule.txt"""
import os, math, pickle, random
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, 'd2formula.py')).read().split("w=(1,9,11,2,2); E=Eof(w)")[0])
E = (-575, -232, -518, -209); m = 28
g, V = pickle.load(open(os.path.join(HERE, 'vals_1_9_11_2_2_1000.pkl'), 'rb'))
random.seed(5); C = Counter()
for d, e, N, _ in random.sample(V, 1500):
    X, Y = E[0]*e+E[1]*N, E[2]*e+E[3]*N; flip = Y < 0
    if flip: X, Y = -X, -Y
    v = d2form(E, m, X, Y)
    C[('flipped' if flip else 'not flipped', 'd2 same' if v == d else 'd2 opposite' if v == -d else 'OTHER')] += 1
for k, n in sorted(C.items()): print(n, k)
print('rule holds' if set(C) <= {('flipped', 'd2 same'), ('not flipped', 'd2 opposite')} else 'RULE FAILS')
