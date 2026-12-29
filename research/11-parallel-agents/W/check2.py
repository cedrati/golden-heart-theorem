"""verification EXACTE (Fractions) de d2_closed contre les 43 578 valeurs du pkl (|d2|)"""
import os, sys, pickle
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from wlib import *
E = Eof((1,9,11,2,2)); m = 28; Yh = Yh_matrix(E)
print('Y(h) =', Yh)
g, V = pickle.load(open(os.path.join(HERE, '..', 'C', 'vals_1_9_11_2_2_1000.pkl'), 'rb'))
bad = 0
for d, e, N, cp in V:
    r = d2_closed(E, m, e, N, Yh)[0]
    if r.denominator != 1 or abs(r) != abs(d): bad += 1
print('checked', len(V), 'mismatches', bad)
