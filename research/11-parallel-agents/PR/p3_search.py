"""Step 3: coincidence search for the survivors of PREDICTIONS.md, with the existing search s3.c (10-first-seeds, compiled here
as ./s3): for each rotation of the word, starting points e/N with |e| <= 3N and N0 <= N <= NM, evaluated modulo 2^61-1 at two
points; the first point found is then checked EXACTLY (exact.check, Laurent polynomials over Q(u)).
Usage: p3_search.py STAGE N0 NMfactor_or_abs  (stage A: N <= 13m ; B, C: absolute bounds, only for undecided classes)."""
import sys, os, subprocess, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from multiprocessing import Pool
from exact import check
def E0_of(w):
    a, b, c, d = 1, 0, 0, 1
    for x in w: a, b, c, d = a*x + b, a, c*x + d, c
    return (-a, -b, -c, -d)
def job(a):
    m, w, N0, NM = a
    rots = [w[i:] + w[:i] for i in range(len(w))]
    inp = ''.join('%d %d %d %d %d %d\n' % ((i, m) + E0_of(r)) for i, r in enumerate(rots))
    for r in rots:
        E = E0_of(r); assert E[0]*E[3] - E[1]*E[2] == -1
    out = subprocess.run([os.path.join(HERE, 's3'), str(NM), str(N0)], input=inp, capture_output=True, text=True).stdout.split('\n')
    best = None; tried = 0
    for line in out:
        if not line.strip(): continue
        i, e, N, cnt = map(int, line.split()); tried += cnt
        if N >= 0 and (best is None or N < best[2]): best = (i, e, N)
    ex = None
    if best:
        ok, cp = check(E0_of(rots[best[0]]), m, best[1], best[2]); ex = bool(ok)
    return m, w, N0, NM, best, ex, tried
if __name__ == '__main__':
    stage, N0, NMa = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    todo = [l.split('\t') for l in open(os.path.join(HERE, 'p1_classes.tsv')) if not l.startswith('#')]
    todo = [(int(r[0]), tuple(map(int, r[1].split()))) for r in todo if r[4] == 'OUI' and r[3] == '1']
    if stage != 'A':   # only classes undecided after the previous stages
        done = set()
        for fn in os.listdir(HERE):
            if fn.startswith('p3_') and fn.endswith('.jsonl'):
                for l in open(os.path.join(HERE, fn)):
                    z = json.loads(l)
                    if z['found'] and z['exact']: done.add((z['m'], tuple(z['word'])))
        todo = [t for t in todo if t not in done]
    args = [(m, w, N0, (13*m if NMa == '13m' else int(NMa))) for m, w in todo]
    with Pool(2) as p, open(os.path.join(HERE, 'p3_stage%s.jsonl' % stage), 'w') as f:
        for m, w, n0, nm, best, ex, tried in p.imap_unordered(job, args):
            z = dict(m=m, word=list(w), N0=n0, NM=nm, found=best is not None, rot_e_N=best, exact=ex, tried=tried)
            f.write(json.dumps(z) + '\n'); f.flush(); print(json.dumps(z), flush=True)
