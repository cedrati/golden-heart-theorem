"""B (3) : congruences de d2 modulo des quantites dependant de c (N, N', Y, z, n=det(f,f'), e, e').
Si gcd(d2, M(c)) restait borne et qu'on savait le prouver par une congruence, d2 != 0 des que M(c) est grand."""
import os, sys, pickle
from math import gcd
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
X = int(sys.argv[1]) if len(sys.argv) > 1 else 400
pts = pickle.load(open(os.path.join(HERE, 'pts_%d.pkl' % X), 'rb'))
E = (-575, -232, -518, -209); m = 28; A = (E[0]-1, E[1], E[2], E[3]-1)
def stats(name, fn):
    r = []
    for e, N, z, Y, d in pts:
        M = abs(fn(e, N, z, Y))
        if M <= 1: continue
        g = gcd(d, M); r.append((g, M))
    big = sum(1 for g, M in r if g * 1 > 0 and g == M)
    frac = [g for g, M in r]
    print('%-6s : n=%d  gcd==M (d2 = 0 mod M) : %d   max gcd %d   gcd/M max %.3f  M median %d' % (
        name, len(r), big, max(frac), max(g/M for g, M in r), sorted(M for g, M in r)[len(r)//2]))
    return r
def ep(e, N): return (A[0]*e+A[1]*N)//m
def Np(e, N): return (A[2]*e+A[3]*N)//m
stats('N', lambda e, N, z, Y: N)
stats("N'", lambda e, N, z, Y: Np(e, N))
stats('e', lambda e, N, z, Y: e)
stats("e'", lambda e, N, z, Y: ep(e, N))
stats('Y', lambda e, N, z, Y: Y)
stats('z', lambda e, N, z, Y: z)
stats('n', lambda e, N, z, Y: e*Np(e, N) - N*ep(e, N))
stats('NN\'', lambda e, N, z, Y: N*Np(e, N))
# d2 mod N : est-ce une fonction 'Dedekind' de (e mod N, e^-1 mod N) ? test : d2 mod N contre polynome en e, ebar
