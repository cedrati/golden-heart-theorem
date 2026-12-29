"""d2_closed contre le calcul direct par jets (jet2 de C) sur 12 classes fertiles, N<=25 : egalite des |d2|"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from wlib import *
from jet2 import d2 as d2jet, Mj
from fertile import classes
tot = bad = 0
for ab, w in classes()[::14]:
    E = Eof(w); m = ab; M = Mj(E); Yh = Yh_matrix(E)
    for N in range(1, 26):
        for e in range(-3*N, 3*N+1):
            if math.gcd(e, N) != 1: continue
            r = d2_closed(E, m, e, N, Yh)
            if r is None: continue
            j = d2jet(E, m, M, e, N)[0]; tot += 1; bad += abs(r[0]) != abs(j)
print('classes testees:', len(classes()[::14]), 'c admissibles:', tot, 'desaccords:', bad)
