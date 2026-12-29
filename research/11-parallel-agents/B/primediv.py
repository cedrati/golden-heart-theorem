"""B (3) : pour p premier > 7 divisant M(c), frequence de p | d2, comparee a l'attente 'aleatoire' sum 1/p."""
import os, sys, pickle
from sympy import factorint
HERE = os.path.dirname(os.path.abspath(__file__))
X = int(sys.argv[1]) if len(sys.argv) > 1 else 400
pts = pickle.load(open(os.path.join(HERE, 'pts_%d.pkl' % X), 'rb'))
E = (-575, -232, -518, -209); m = 28; A = (E[0]-1, E[1], E[2], E[3]-1)
def ep(e, N): return (A[0]*e+A[1]*N)//m
def Np(e, N): return (A[2]*e+A[3]*N)//m
F = {'N': lambda e, N, z, Y: N, "N'": lambda e, N, z, Y: Np(e, N), 'e': lambda e, N, z, Y: e,
     "e'": lambda e, N, z, Y: ep(e, N), 'Y': lambda e, N, z, Y: Y, 'z': lambda e, N, z, Y: z,
     'n': lambda e, N, z, Y: e*Np(e, N)-N*ep(e, N), 'N+e': lambda e, N, z, Y: N+e, 'N-e': lambda e, N, z, Y: N-e}
for name, fn in F.items():
    obs = 0; exp = 0.0; cnt = 0
    for e, N, z, Y, d in pts:
        M = abs(fn(e, N, z, Y))
        if M < 2: continue
        for p in factorint(M):
            if p <= 7: continue
            cnt += 1; exp += 1/p
            if d % p == 0: obs += 1
    print('%-4s : paires (c,p) %6d   p|d2 observe %5d   attendu (1/p) %.1f' % (name, cnt, obs, exp))
