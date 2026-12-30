"""minY generique (toute classe) : representant de plus petit Y dans l'E-orbite."""
from gaplib import *
def minY_cls(cls):
    I = info(cls); E = tuple(int(x) for x in I['EzY']); Ei = (-E[3], E[1], E[2], -E[0])
    def nz(v): return v if v[1] > 0 else (-v[0], -v[1])
    def f(z, Y):
        best = (z, Y); v = w = (z, Y)
        for _ in range(6):
            v = nz(MF.app(E, v)); w = nz(MF.app(Ei, w))
            for u in (v, w):
                if 0 < u[1] < best[1]: best = u
        return best
    return f
import sys
minY = minY_cls(sys.argv[1] if len(sys.argv) > 1 else 'twins')
