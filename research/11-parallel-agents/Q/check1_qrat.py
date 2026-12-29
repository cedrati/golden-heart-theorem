"""(a) v_c[0]/v_c[1] = u [c]_{u^2} ; (b) developpement d'Ovsienko A,B."""
import random, sys
from fractions import Fraction as Fr
from math import gcd
from qlib import lib, qrat_val, qrat_ser, OvsA, OvsB
import sympy as sp

random.seed(1)
cs = set()
while len(cs) < 3000:
    N = random.randint(1, 400); e = random.randint(-1500, 1500)
    if gcd(e, N) == 1: cs.add((e, N))
cs = sorted(cs) + [(e, 1) for e in range(-6, 7)] + [(1, 0)]
us = [Fr(2), Fr(3, 2), Fr(5, 7), Fr(-11, 3)]
bad = 0
for e, N in cs:
    v = lib.vc(e, N)
    for u in us:
        v0, v1 = v[0].ev(u), v[1].ev(u)
        if N == 0:
            bad += (v1 != 0); continue
        bad += (v0 != u * v1 * qrat_val(Fr(e, N), u*u))
print('(a) eval en 4 points u :', len(cs), 'c, echecs', bad)
# preuve symbolique exacte pour un echantillon
u = sp.symbols('u')
def qrat_sym(x, q):
    x = sp.Rational(x); n = sp.floor(x); y = x - n
    def qi(n):
        return sum(q**i for i in range(n)) if n >= 0 else -q**n*qi(-n)
    if y == 0: return qi(int(n))
    return q**n*(-1/(q*qrat_sym(-1/y, q))) + qi(int(n))
bad = 0; cnt = 0
for e, N in cs[:: 300]:
    if N == 0: continue
    v = lib.vc(e, N)
    v0 = sum(c*u**(i+v[0].s) for i, c in enumerate(v[0].coeffs()))
    v1 = sum(c*u**(i+v[1].s) for i, c in enumerate(v[1].coeffs()))
    cnt += 1; bad += sp.simplify(sp.cancel(v0/v1 - u*qrat_sym(Fr(e, N), u**2))) != 0
print('(a) identite symbolique (sympy) :', cnt, 'c, echecs', bad)
# (b) Ovsienko
bad = 0
for e, N in cs[:800]:
    if N == 0: continue
    x = Fr(e, N); s = qrat_ser(x)
    bad += (s.a[0] != x or s.a[1] != OvsA(x) or s.a[2] != OvsB(x))
print('(b) [x]_{e^h} = x + A h + B h^2 (formules d Ovsienko, s3 eq. 6.6) :', 800, 'c, echecs', bad)
