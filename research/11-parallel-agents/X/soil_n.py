"""n = |det(c', c)| et distances (d(c), d(c')) des sols connus (listes de H)."""
from common import *
from farey import Strip, fdist
L = {(1,1,1,7,9): [(161,128),(-101,652),(-227,1849)], (1,2,1,6,3,2,2): [(-17,5),(-41,15),(247,170)],
     (1,1,2,1,6,3,3): [(521,309),(-187,1017)], (1,1,2,3,4,1,5): [(-285,1594)],
     (1,1,3,3,6,1,2): [(456,269),(-456,991),(1872,2393)], (1,1,5,1,4,3,2): [(103,174),(653,474),(-623,2946)],
     (1,1,1,9,7): [(-101,753)]}
for w, cs in L.items():
    E = Eof(w); m = mval(E); M = Mof(E); S = Strip(E)
    for c in cs:
        D, cp = Dc(E, m, M, *c)
        n = abs(c[0]*cp[1]-c[1]*cp[0])
        print(w, 'c', c, 'sol', D.iszero(), "c'", cp, 'n', n, 'd(c)', fdist(S, c)[0], "d(c')", fdist(S, cp)[0], 'cf', cf(*c))
