"""PR toolkit: wraps the existing code of research/10-first-seeds (classes, the two conditions) and
research/11-parallel-agents/B3 (Theta), without modifying them."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.dirname(os.path.dirname(HERE))
_P = os.path.join(RES, '10-first-seeds', 'predict.py')
G = {'__file__': _P, '__name__': 'pr'}
_cwd = os.getcwd()
exec(open(_P).read().rsplit("if __name__", 1)[0], G)   # defines classes(m), norm, F, one (the two conditions)
os.chdir(_cwd)
classes, one = G['classes'], G['one']
from cypari import pari
u = pari('u')
def E0_of(w):
    a, b, c, d = 1, 0, 0, 1
    for x in w: a, b, c, d = a*x + b, a, c*x + d, c
    return (-a, -b, -c, -d)
# Theta exactly as B3/s4_spectrum.py: Theta ~ tr(Pi * uK0)/(u^4-u^2+1), Pi = prod (u rho(T))^{c1} (u rho(L))^{c2} ...
uT = pari('[u^2, u; 0, 1]'); uL = pari('[u^2, 0; u, 1]'); uK = pari('[u^2-1, u; u, 1-u^2]')
def theta(w):
    M = pari('[1,0;0,1]')
    for k, c in enumerate(w):
        M = M * ((uT if k % 2 == 0 else uL) ** c)
    tr = pari.trace(M * uK)
    q, r = pari.divrem(tr, pari('u^4-u^2+1'))
    assert r == 0
    while pari.subst(q, 'u', 0) == 0: q = q / u
    return q
def cyclo_split(w):
    """returns (dict n -> multiplicity of Phi_n(u) in Theta, degree in u of the non-cyclotomic rest)"""
    q = theta(w); f = pari.factor(q); cyc = {}; rest = 0
    for i in range(int(pari.matsize(f)[0])):
        p = f[i, 0]; e = int(f[i, 1]); dg = int(pari.poldegree(p))
        if dg == 0: continue
        n = int(pari.poliscyclo(p))
        if n: cyc[n] = cyc.get(n, 0) + e
        else: rest += dg * e
    return cyc, rest
def C1(w):
    """C1: cyclotomic part of Theta exactly Phi2(q)^2 Phi4(q)^2 = Phi4(u)^2 Phi8(u)^2, and non-cyclotomic rest of positive degree"""
    cyc, rest = cyclo_split(w)
    return (cyc == {4: 2, 8: 2} and rest > 0), cyc, rest
