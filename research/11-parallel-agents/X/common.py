"""Outils piste X : importe ../C, ../O, ../G, ../H (chemins relatifs)."""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
for d in ('../H', '../G', '../C', '../O'):
    sys.path.insert(0, os.path.join(HERE, d))
from lib import Eof, Mof, Dc, cprime, cf
from fastd2 import D2
def norm(a, b):
    if b < 0 or (b == 0 and a < 0): a, b = -a, -b
    return (a, b)
def mval(E):
    d = (E[0]-1)*(E[3]-1)-E[1]*E[2]; m = math.isqrt(abs(d)); assert m*m == abs(d); return m
def adm(E, m, e, N):
    p = (E[0]-1)*e+E[1]*N; q = E[2]*e+(E[3]-1)*N
    return math.gcd(e, N) == 1 and p % m == 0 and q % m == 0 and math.gcd(p, q) == m
def transpose(E): return (E[0], E[2], E[1], E[3])
