"""S2 (tache A2) : quel est l'invariant mod 32 et mod 49 ?
(a) fonctionnelles lineaires phi(Q) = alpha A + beta B + gamma C (mod M) constantes sur l'orbite affine de chaque classe ;
    on donne le module des phi invariantes et leurs valeurs par classe.
(b) K := Y^2 H(z/Y) mod M est-il une forme quadratique q_K(z,Y) mod M sur X ?  (resolution mod M + test sur tous les points)
(c) lecture en termes de d2 : d2 = K + Q_cl ; valeur de d2 mod 32 / mod 49 sur des sous-ensembles intrinseques."""
import sys, itertools
from collections import Counter, defaultdict
from qc2lib import *
G = genset('A', 101)
orbs = {}
for M in (32, 49, 64, 7, 16):
    for k in DATA: orbs[(M, k)] = orbitM(Qint(k), M, G)
for M in (16, 32, 64, 49, 7):
    inv = []
    for al, be, ga in itertools.product(range(M), repeat=3):
        if (al, be, ga) == (0, 0, 0): continue
        ok = True
        for k in DATA:
            vals = {(al*a + be*b + ga*c) % M for a, b, c in orbs[(M, k)]}
            if len(vals) != 1: ok = False; break
        if ok: inv.append((al, be, ga))
    # garder des generateurs simples : ceux d'ordre maximal en premier
    show = sorted(inv, key=lambda v: (sum(1 for x in v if x), v))[:6]
    vals = {k: [(sum(x*y for x, y in zip(phi, next(iter(orbs[(M, k)])))) % M) for phi in show] for k in DATA}
    print('(a) M=%d : %d fonctionnelles invariantes non nulles ; exemples %s' % (M, len(inv), show))
    for k in DATA: print('      %-6s valeurs : %s' % (k, vals[k]))
# (b)
pts = [(z, Y) for Y in range(1, 120) for z in range(-3*Y, 3*Y+1) if inX(z, Y)]
K = {p: int(Y2H(*p)) for p in pts}
import random
for M in (16, 32, 64, 3, 5, 7, 49, 240, 1680):
    # forme quadratique ? on teste toutes les formes mod M sur un echantillon puis sur tout
    sample = random.Random(M).sample(pts, 60)
    sols = []
    if M <= 64 or M in (240,):
        rng = range(M)
        for a in rng:
            for b in rng:
                for c in rng:
                    if all((a*z*z + b*z*Y + c*Y*Y - K[(z, Y)]) % M == 0 for z, Y in sample[:6]):
                        if all((a*z*z + b*z*Y + c*Y*Y - K[(z, Y)]) % M == 0 for z, Y in sample):
                            sols.append((a, b, c))
        good = [s for s in sols if all((s[0]*z*z + s[1]*z*Y + s[2]*Y*Y - K[(z, Y)]) % M == 0 for z, Y in pts)]
        print('(b) M=%4d : K = forme quadratique mod M sur X ? %s %s' % (M, 'OUI' if good else 'non', good[:3]))
# (c) d2 mod 32 : part de d2 = 0 mod 32 ; et selon z = Y ou z = -Y mod 4 (non intrinseque : seulement pour voir)
for k in DATA:
    Q = Qint(k); c = Counter(); c4 = defaultdict(Counter)
    for (z, Y) in pts:
        d = K[(z, Y)] + ev(Q, (z, Y)); c[(d % 32)//16] += 1; c4[(z*Y) % 4][(d % 32)//16] += 1
    print('(c) %-6s d2 mod 32 : %s ; d2/16 mod 2 selon zY mod 4 : %s' % (k, dict(c), {t: dict(v) for t, v in sorted(c4.items())}))
