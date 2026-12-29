"""B (3) : d2 mod q est-il une fonction de (z mod q, Y mod q) ? (q = p^k). Si oui, d2 est q-adiquement
'continue' et une obstruction p-adique exige que l'extension continue n'ait pas de zero."""
import os, sys, pickle
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
X = int(sys.argv[1]) if len(sys.argv) > 1 else 400
pts = pickle.load(open(os.path.join(HERE, 'pts_%d.pkl' % X), 'rb'))
for q in (7, 49, 343, 2401, 16, 32, 64, 128, 256, 9, 27, 81, 25, 125, 11, 13, 121):
    # d2 mod (q*240-part): on teste d2/240 mod q si 240 et q partagent ; on teste d2 mod 240*q
    M = 240*q
    tab = defaultdict(set)
    for e, N, z, Y, d in pts: tab[(z % q, Y % q)].add(d % M)
    nonfun = sum(1 for v in tab.values() if len(v) > 1)
    print('q=%5d  classes (z,Y) mod q vues : %6d   classes ou d2 mod 240q n\'est pas constant : %d' % (q, len(tab), nonfun))
