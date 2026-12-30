"""TI step 2a: Theta for all 1309 classes (fast exact), checked against B3 (sympy) on 10 classes.
Writes ti2_theta.pkl (dict word -> Theta as dict in q) and ti2_theta.txt."""
import os, sys, pickle, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '../B3'))
from tilib import *
out = []; P = lambda *a: out.append(' '.join(map(str, a)))
import b3lib as B, sympy as sp
CL = [(1,9,11,2,2),(1,2,2,11,9),(1,1,1,2,1,2,1,2,6),(2,2,5,5,5),(1,4,8,3,5),(1,27,27),(2,5,3,3,6),(1,1,1),(3,1,2)]
for w in CL:
    rh = B.rhoB(B.h_braid(w)); Th = sp.expand(sp.cancel(-(rh*B.K0).trace()/B.N6))
    mine = sum(v*B.u**k for k, v in theta(w).items())
    P('check vs b3lib', w, sp.expand(Th - mine) == 0)
rows = [x.rstrip('\n').split('\t') for x in open(os.path.join(HERE, '../X/scan_all.tsv'))][1:]
TH = {}; t0 = time.time(); bad = 0
for r in rows:
    w = tuple(map(int, r[1].split())); th = theta(w); TH[w] = th
    m = int(r[0]); val1 = sum(th.values())
    sym = all(th.get(k) == th.get(-k) for k in th)
    if not (val1 == m*m and sym): bad += 1
P('all 1309: Theta symmetric u<->1/u, Theta(u=1)=m^2 ; failures:', bad, ' time %.1fs' % (time.time()-t0))
pickle.dump(TH, open(os.path.join(HERE, 'ti2_theta.pkl'), 'wb'))
open(os.path.join(HERE, 'ti2_theta.txt'), 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
