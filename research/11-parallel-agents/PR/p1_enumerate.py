"""Step 1: enumerate the classes for a-b = m in [lo, hi] (classes() of 10-first-seeds/adn.py), apply the cheap exclusions
(parity: even word sum => sterile, Lean E2Bridge.d2_odd; the two conditions of Seeds.lean/Palindrome.lean via predict.one),
and compute C1 (prlib.C1) for every class. Appends one line per class to p1_classes.tsv. No coincidence search here."""
import sys; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from prlib import *
from multiprocessing import Pool
from collections import Counter
def job(a):
    m, k, E = a; w = k[2]
    r = one((m, k, E))[2]                       # 'pas norme' / 'ideal non' / 'OUI'
    c1, cyc, rest = C1(w)
    return m, w, E, sum(w) % 2, r, c1, cyc, rest
if __name__ == '__main__':
    lo, hi = map(int, sys.argv[1:3]); out = os.path.join(HERE, 'p1_classes.tsv')
    with Pool(2) as p:
        for m in range(lo, hi + 1):
            D = classes(m); R = p.map(job, [(m, k, E) for k, E in D.items()], chunksize=2)
            with open(out, 'a') as f:
                for m_, w, E, par, r, c1, cyc, rest in sorted(R, key=lambda z: z[1]):
                    f.write('%d\t%s\t%s\t%d\t%s\t%s\t%s\t%d\n' % (m_, ' '.join(map(str, w)), ' '.join(map(str, E)), par, r, int(c1),
                            ' '.join('%d^%d' % kv for kv in sorted(cyc.items())), rest))
            c = Counter((x[4], x[3]) for x in R)
            print('m', m, 'classes', len(R), dict(c), 'C1 among passing odd:', sum(1 for x in R if x[4] == 'OUI' and x[3] == 1 and x[5]),
                  'C1 among all:', sum(1 for x in R if x[5]), flush=True)
