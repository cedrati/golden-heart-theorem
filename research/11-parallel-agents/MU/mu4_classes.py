"""MU4 : meme fonction quantique-modulaire H pour 6 classes de m = 28, cibles quadratiques differentes.
H(x) = 1120 [196 S3(x/14) - S3(14x)] - 25610 x^3   (= -(1680/pi^3) Im lim F~(x+i0) - 25610 x^3, cf. MU2)
Verifie : d2(f) = Y^2 [H(x) + Q_cl(x,1)], x = z/Y, V_cl f = (14z, Y), avec V_cl et Q_cl de MF/t5 (exact),
puis liste les zeros (classes fertiles) et le plus petit |d2| (jumelles) parmi les points testes."""
import sys
from fractions import Fraction as Fr
from math import gcd
from mulib import S3
import mflib as MF
DATA = {  # (mot) : (V, Q_cl) lus dans MF/t5_universal.txt
 (1, 9, 11, 2, 2): ((1, -101, 0, 1), (-799680, -7578070, -22673280)),
 (1, 2, 2, 11, 9): ((133, -1, 1, 0), (767760, -7672150, 25551120)),
 (2, 2, 5, 5, 5): ((76, -1, 1, 0), (434280, -2455750, 4631592)),
 (1, 1, 1, 2, 1, 2, 1, 2, 6): ((1, -136, 0, 1), (-768600, -7685830, -25605720)),
 (1, 4, 8, 3, 5): ((1, -32, 0, 1), (-120120, -162790, -59640)),
 (1, 5, 3, 8, 4): ((110, -1, 1, 0), (621600, -5031430, 13581120)),
}
def H(x): return 1120*(196*S3(x/14) - S3(14*x)) - 25610*x**3
NB = int(sys.argv[1]) if len(sys.argv) > 1 else 120
for w, (V, Q) in DATA.items():
    cl = MF.setup(w); bad = n = 0; zeros = []; mn = None
    for N in range(1, NB):
        for e in range(-3*N, 3*N):
            f = (e, N)
            if gcd(e, N) != 1 or not MF.admissible(cl, f) or MF.app(cl['A'], f)[1] == 0: continue
            y1, Y = V[0]*e + V[1]*N, V[2]*e + V[3]*N
            if Y == 0: continue
            assert y1 % 14 == 0; z = y1//14; x = Fr(z, Y)
            val = Y*Y*(H(x) + Q[0]*x*x + Q[1]*x + Q[2])
            ref = MF.d2(cl, f); n += 1; bad += val != ref
            if ref == 0: zeros.append(Fr(e, N))
            elif mn is None or abs(ref) < mn[0]: mn = (abs(ref), Fr(e, N))
    disc = Q[1]**2 - 4*Q[0]*Q[2]
    print(w, ': d2 = Y^2[H + Q_cl] echecs %d / %d ; disc Q_cl = %d (%s) ; zeros N<%d : %s ; plus petit |d2| non nul : %s'
          % (bad, n, disc, 'definie' if disc < 0 else 'indefinie', NB, [str(t) for t in zeros[:6]] + (['...%d' % len(zeros)] if len(zeros) > 6 else []), mn))
