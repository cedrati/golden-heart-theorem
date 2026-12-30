"""GAP6 : controle.  Pour chaque orbite de pgcd 1680 (et la cousine t=+-2, pgcd 336) : nombre d'orbites avec |s| <= X
(X = 40*1680), plus petit niveau non nul, et longueur du plus long trou dans [0, 40] ; n <= 1e9 (gap2, complet)."""
import json
from collections import Counter
CASES = [('twins', 2, 1680), ('witness', 1, 1680), ('c1835', 1, 1680), ('cousin', 2, 336), ('twins', 1, 240), ('twins', 3, 240),
         ('witness', 2, 240), ('witness', 3, 240), ('c1835', 2, 240), ('c1835', 3, 240)]
for c, t0, u in CASES:
    J = json.load(open('gap2_%s_1000000000.json' % c))
    S = [d*(1 if n > 0 else -1) for z, Y, n, d in J['pts'] if min((z*Y) % 7, 7 - (z*Y) % 7) == t0]
    X = 40*1680
    cnt = sum(1 for s in S if abs(s) <= X)
    lev = sorted(set(abs(s)//u for s in S if abs(s) <= X))
    holes = [k for k in range(0, X//u + 1) if k not in lev]
    # plus long trou (suite d'entiers consecutifs absents) dans [0, X/u]
    best = (0, None); run = []
    for k in range(0, X//u + 2):
        if k in holes: run.append(k)
        else:
            if len(run) > best[0]: best = (len(run), (run[0], run[-1]))
            run = []
    print('%-8s t=+-%d unite %4d : orbites |s|<=40*1680 : %5d ; niveaux (|s|<=40*1680) : %s ; plus long trou : %s' % (c, t0, u, cnt, lev[:22], best))
