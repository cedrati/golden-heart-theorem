"""AR7 : coefficient dominant des polynomes de famille d2(t) selon la pointe c0 = [w] = P/Q.
Prediction (AR7, preuve ecrite au rapport a partir de AR1) : si c0 n'est pas admissible, d2(t) est de degre 3 et
son coefficient de t^3 vaut 14^3 * eps * R(c0), R = 1120 [196 rho(P, 14Q) - rho(14P, Q)] - (0 si Q != 0),
ou rho(h, k) = 1/(120 kk^4) * kk^... (voir rapport) ; on se contente ici de tabuler le coefficient exact
contre (pgcd(P,14), pgcd(Q,14)) et, pour c0 admissible, le coefficient de t^2 contre d2(c0)."""
import random
from collections import defaultdict
from ar5lib import *
random.seed(7)
for name in ('twins', 'witness', 'cousin'):
    w0, V, Q = CLASSES[name]
    tab = defaultdict(set); rat = defaultdict(set)
    for _ in range(400):
        w = [random.randint(-12, 12)] + [random.randint(1, 9) for _ in range(random.randint(0, 4))]
        tail = [random.randint(1, 5) for _ in range(random.randint(0, 2))]
        a, b, c, d = Mw(w); P_, Q_ = a, c
        if Q_ < 0: P_, Q_ = -P_, -Q_
        for t0, co, zs in fam(Q, w, tail):
            dg = max([k for k in range(4) if co[k] != 0], default=-1)
            key = (gcd(P_, 14), gcd(Q_, 14))
            tab[key].add((dg, abs(co[3]) if dg == 3 else None))
            if dg <= 2 and admissible_zY(P_, Q_) and Q_ > 0:
                p, q = tailv(tail)
                rat[key].add(co[2]/(d2_bhk(Q, P_, Q_)*14*14*p*p) if p else None)
    print('==', name, w0)
    for k in sorted(tab): print('   (pgcd(P,14), pgcd(Q,14)) = %s : (degre, |coef t^3|) %s' % (k, sorted(tab[k], key=str)))
    for k in sorted(rat): print('   pointe admissible %s : coef(t^2) / (14^2 p_tail^2 d2(c0)) = %s' % (k, sorted(rat[k], key=str)))
