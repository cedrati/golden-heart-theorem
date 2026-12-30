"""Task 2: the braids of the m=28 classes. Exact (sympy) except volumes (SnapPy, separate script)."""
import sys
from b3lib import *
CL = {'twins': (1,9,11,2,2), 'mirror': (1,2,2,11,9), 'witness': (1,1,1,2,1,2,1,2,6),
      'witness*': (1,1,1,6,2,1,2,1,2), 'cousin': (2,2,5,5,5), 'c14835': (1,4,8,3,5), 'c15384': (1,5,3,8,4),
      'c1_27_27': (1,27,27), 'ster25336': (2,5,3,3,6), 'ster26335': (2,6,3,3,5)}
def sq(p):
    """is Laurent poly p (in t) +- t^k * f^2 ? return f or None"""
    p = sp.factor(p); n, dd = sp.fraction(sp.together(p))
    c, fl = sp.factor_list(sp.expand(n))
    if any(e % 2 for q, e in fl if sp.degree(q, t) > 0 and q != t): return None
    f = sp.Integer(1)
    for q, e in fl:
        if q != t and sp.degree(q, t) > 0: f *= q**(e//2)
    return sp.expand(f), c
def info(name, w, out):
    P = lambda *a: out.append(' '.join(str(x) for x in a))
    E0 = E0_of(w); h0 = E0*W
    P(f'== {name} word={w} len={len(w)} sum={sum(w)}')
    P('  E0 =', E0.tolist(), ' tr =', E0.trace(), ' det =', E0.det(), ' E0 mod 2 =', (E0 % 2).tolist())
    hb = h_braid(w); P('  h-lift check pi(hb)==h0:', piZ(hb) == h0, ' e(h-lift) =', esum(hb), ' perm(h-lift Delta) =', perm(hb + [1,2,1]))
    bw = class_braid(w); assert piZ(bw) == E0*E0
    P('  class braid beta_w = lift of E0^2: length', len(bw), ' e =', esum(bw), ' perm =', perm(bw), ' components =', cycles(perm(bw)))
    P('  pairwise crossing sums/2 (linking numbers if pure):', linking(bw))
    inf_, F, sup = garside(bw); P('  Garside: inf =', inf_, ' sup =', sup, ' canonical length =', sup - inf_)
    Bt = burau(bw); trB = sp.expand(Bt.trace()); dB = sp.factor(sp.expand(Bt.det()))
    P('  det psi(beta_w) =', dB)
    Al = sp.factor(sp.cancel(sp.expand((sp.eye(2) - Bt).det()) / (1 + t + t**2)))
    P('  Alexander(closure) = det(I-psi)/(1+t+t^2) =', Al)
    P('  |Alexander(-1)| = det(link) =', abs(Al.subs(t, -1)), ' m^4 =', 28**4 if sum(1 for _ in [0]) else '')
    r = sq(Al); P('  Alexander is a square (up to unit)?', r is not None)
    # tr(rho(h0)K0) and Theta
    R = sp.simplify(ev([], rs1, rs2))
    # rho(h0): use rho on the lift (rho factors through SL2(Z)), rho(h-lift) = rho(h0)
    rh = rhoB(hb); tau = sp.expand((rh*K0).trace())
    Th = sp.factor(sp.cancel(-tau/N6))
    P('  tr(rho(h0)K0) / N6 = -Theta, Theta =', Th)
    Th_t = sp.factor(sp.cancel(sp.expand(Th.subs(u, sp.sqrt(-t)))))
    ratio = sp.factor(sp.cancel(Al / Th_t**2))
    P('  Alexander / Theta(t)^2 =', ratio)
    # factor degrees of Theta in u
    n, dd = sp.fraction(sp.together(Th)); c, fl = sp.factor_list(sp.expand(n))
    P('  Theta factors (deg in u, mult):', [(sp.degree(q, u), e) for q, e in fl if q != u])
    x = sp.factor(sp.cancel(sp.expand(-d**2 - tau)))
    n2, _ = sp.fraction(sp.together(x)); c2, fl2 = sp.factor_list(sp.expand(n2))
    P('  -d^2 - tr = x xbar ; its factors (deg in u, mult):', [(sp.degree(q, u), e) for q, e in fl2 if q != u])
    return dict(E0=E0, bw=bw, hb=hb, Al=Al, Th=Th)
if __name__ == '__main__':
    out = []; R = {}
    for k, w in CL.items(): R[k] = info(k, w, out); print('\n'.join(out[-14:]), flush=True)
    open('s2_classes.txt', 'w').write('\n'.join(out) + '\n')
