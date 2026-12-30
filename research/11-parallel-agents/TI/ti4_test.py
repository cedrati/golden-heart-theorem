"""TI step 4: distributions of tau1..tau4 for fertile vs sterile (twins read from ti3_twins.tsv only at the end, flag --twins)."""
import os, sys
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
R = [l.rstrip('\n').split('\t') for l in open(os.path.join(HERE, 'ti3_circle.tsv'))]; H = R[0]; R = R[1:]
col = {h: i for i, h in enumerate(H)}
def f(r, k): return r[col[k]]
out = []; P = lambda *a: out.append(' '.join(map(str, a)))
for key in ('tau1', 'tau2', 'tau3', 'tau3p', 'tau4'):
    for grp, sel in (('fertile', lambda r: f(r, 'status') == 'GIVES'),
                     ('sterile negative-t', lambda r: f(r, 'status') == 'NONE' and f(r, 'reason') == 'negative'),
                     ('sterile other (zero mod / ideal)', lambda r: f(r, 'status') == 'NONE' and f(r, 'reason') != 'negative')):
        c = Counter(f(r, key) for r in R if sel(r))
        P(key, '|', grp, '(%d):' % sum(c.values()), dict(sorted(c.items(), key=lambda kv: (len(kv[0]), kv[0]))))
    # m = 28 only
    c = Counter((f(r, 'status'), f(r, key)) for r in R if f(r, 'm') == '28')
    P(key, '| m=28 :', dict(sorted(c.items())))
    P()
if '--twins' in sys.argv:
    T = [l.rstrip('\n').split('\t') for l in open(os.path.join(HERE, 'ti3_twins.tsv'))][1:]
    P('== twins (read after the criteria were fixed) ==')
    for r in T: P(f(r, 'word'), {k: f(r, k) for k in ('cycTheta', 'nonTheta(deg,mult,ncirc)', 'tau1', 'tau2', 'cycF', 'nonF', 'tau3', 'tau3p', 'tau4')})
name = 'ti4_test_twins.txt' if '--twins' in sys.argv else 'ti4_test.txt'
open(os.path.join(HERE, name), 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
