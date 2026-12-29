"""B : loi mod 7 explicite : d2/240 = 2t - t^{-1} (mod 7), t = zY, (14z, Y) = V f ; signe de d2 = convention fastd2."""
import os, sys, pickle
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'O'))
from fastd2 import D2
E = (-575, -232, -518, -209); d2 = D2(E, 28); V = (-317, -127, 5, 2)
g, Vals = pickle.load(open(os.path.join(HERE, '..', 'C', 'vals_1_9_11_2_2_1000.pkl'), 'rb'))
bad = 0
for _, e, N, cp in Vals:
    d = d2(e, N); y1, Y = V[0]*e+V[1]*N, V[2]*e+V[3]*N; t = (y1//14)*Y % 7
    if (d//240 - 2*t + pow(t, -1, 7)) % 7: bad += 1
print('points', len(Vals), 'echecs de d2/240 = 2t - 1/t mod 7 :', bad)
