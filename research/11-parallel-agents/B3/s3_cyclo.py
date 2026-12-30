"""Task 3 candidate: cyclotomic vs non-cyclotomic part of Theta (Alexander(closure of class braid) = Theta^2/t).
Theta = -tr(rho(h)K0)/N6 depends only on the class (trace of the twisted Burau image of E)."""
import sys, sympy as sp
from b3lib import *
from s2_classes import CL
def cyc_index(q):
    """n if q (in u) is the n-th cyclotomic polynomial, else None"""
    dg = sp.degree(q, u)
    for n in range(1, 400):
        if sp.totient(n) == dg and sp.expand(sp.cyclotomic_poly(n, u) - q) == 0: return n
    return None
def theta(w):
    hb = h_braid(w); rh = rhoB(hb); tau = sp.expand((rh*K0).trace())
    return sp.factor(sp.cancel(-tau/N6))
def split(Th):
    n, _ = sp.fraction(sp.together(Th)); c, fl = sp.factor_list(sp.expand(n))
    cyc, non = [], []
    for q, e in fl:
        if q == u: continue
        k = cyc_index(q)
        (cyc.append((k, e)) if k else non.append((sp.degree(q, u), e, q)))
    return c, cyc, non
def mahler(q):
    rts = sp.Poly(q, u).nroots(n=30)
    return sp.prod([max(1, abs(r)) for r in rts]) * abs(sp.Poly(q, u).LC())
if __name__ == '__main__':
    out = []
    for k, w in CL.items():
        c, cyc, non = split(theta(w))
        out.append(f'{k:10s} {str(w):28s} cyclotomic Phi_n^e (in u): {cyc}  non-cyclotomic (deg in u, mult): {[(a,b) for a,b,_ in non]}'
                   + (f'  Mahler={float(sp.prod([mahler(q)**e for _,e,q in non])):.6f}' if non else ''))
        print(out[-1], flush=True)
    open('s3_cyclo.txt', 'w').write('\n'.join(out) + '\n')
