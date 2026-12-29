import os, sys, pickle, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from wlib import *
E = Eof((1,9,11,2,2)); m = 28
g, V = pickle.load(open(os.path.join(HERE, '..', 'C', 'vals_1_9_11_2_2_1000.pkl'), 'rb'))
random.seed(1); S = random.sample(V, 2000)
bad = 0; sg = {}
for d, e, N, cp in S:
    r = d2_decomp(E, m, e, N)
    if r[0] != d and r[0] != -d: bad += 1
    sg[r[0] == d] = sg.get(r[0] == d, 0) + 1
print('mismatch |d2|:', bad, 'sign agree counts', sg)
