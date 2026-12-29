import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from wlib import *
from jet2 import d2 as d2jet, Mj
E = Eof((1,9,11,2,2)); m = 28; M = Mj(E)
for c in [(-13,5),(-1,9),(-23,11),(5,11),(17,15),(53,27),(-5,17)]:
    r = d2_decomp(E, m, *c)
    y, G = yof(gmat(*c))
    # check phi = Q_{Z(g)}(e1) = (g^{-1} y)_{21}
    Gi = [[G[1][1], -G[0][1]], [-G[1][0], G[0][0]]]
    print(c, d2jet(E, m, M, *c)[0], r[0], phi(gmat(*c)), mm(Gi, y)[1][0], r[1])
