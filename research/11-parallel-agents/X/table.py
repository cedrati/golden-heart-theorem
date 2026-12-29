"""Tableau comparatif : jumelles, 6 classes fertiles 'lointaines', leurs miroirs, la cousine."""
import sys, os, math, re
from common import *
sys.path.insert(0, os.path.join(HERE, '../F')); sys.path.insert(0, os.path.join(HERE, '../T'))
import flib
from lines import D2safe
from farey import Strip, fdist, egcd, det
from sympy import factorint
from sympy.ntheory import legendre_symbol

TWINS = [(1,9,11,2,2), (1,2,2,11,9)]
FAR = [(1,1,1,7,9), (1,2,1,6,3,2,2), (1,1,2,1,6,3,3), (1,1,2,3,4,1,5), (1,1,3,3,6,1,2), (1,1,5,1,4,3,2)]
def rot_canon(w):
    w = tuple(w); return min(w[i:]+w[:i] for i in range(len(w)))
def mirror(w): return rot_canon(tuple(reversed(w)))
CLASSES = TWINS + FAR + [mirror(w) for w in FAR] + [(2,2,5,5,5)]

def reversible(w): return rot_canon(w) == mirror(w)
def genus_chars(f, Dp):
    a, b, c = f; out = {}
    for p in sorted(factorint(abs(Dp))):
        if p == 2: continue
        for (x, y) in [(1,0),(0,1),(1,1),(1,-1),(2,1),(1,2),(2,-1),(1,-2),(3,1),(1,3)]:
            r = a*x*x+b*x*y+c*y*y
            if r % p: out[p] = legendre_symbol(r % p, p); break
    return out
def classinfo(E):
    f, g = flib.formE(E); D = (E[0]+E[3])**2+4; Dp = D//(g*g)
    cyc, gens, table = flib.group(Dp); v = flib.coords(f, Dp)
    return dict(D=D, content=g, cyc=tuple(cyc), coord=v, order=flib.order(v, cyc), genus=flib.genus(v, cyc), chars=genus_chars(f, Dp))

def strip_info(E, m):
    S = Strip(E); verts = [norm(*v) for v in S.verts]
    nadm = sum(1 for v in verts if v[1] > 0 and adm(E, m, *v) or v[1] == 0 and adm(E, m, *norm(E[0]*v[0]+E[1]*v[1], E[2]*v[0]+E[3]*v[1])))
    return S, len(verts), nadm

def layer01_values(E, m, S, J=60):
    """d2 sur les sommets admissibles de la bande (couche 0) et sur les voisins g0+j fp, |j|<=J (couche 1)."""
    d2 = D2safe(E, m); vals = {0: [], 1: []}
    verts = set(norm(*v) for v in S.vset(1))
    for p in S.verts:
        p = norm(*p)
        if p[1] > 0 and adm(E, m, *p): vals[0].append(d2(p))
        a, b = p; g_, x, y = egcd(a, b); g0 = (y, -x)
        for j in range(-J, J+1):
            c = norm(g0[0]+j*a, g0[1]+j*b)
            if c in verts or c[1] == 0: continue
            if adm(E, m, *c): vals[1].append(d2(c))
    return vals

def H_soils(w):
    s = ' '.join(map(str, w)); best = None
    for fn in ('../H/soils_H3000_six.txt', '../H/soils_H800_a.txt', '../H/soils_H800_b.txt'):
        if not os.path.exists(os.path.join(HERE, fn)): continue
        for line in open(os.path.join(HERE, fn)):
            if line.startswith(s+' H='):
                best = line.strip(); break
        if best: break
    return best

if __name__ == '__main__':
    out = open(os.path.join(HERE, 'table.txt'), 'w')
    def P(*a):
        print(*a, flush=True); print(*a, file=out, flush=True)
    for w in CLASSES:
        E = Eof(w); m = mval(E); ci = classinfo(E)
        S, nv, nadm = strip_info(E, m)
        vals = layer01_values(E, m, S)
        allv = vals[0]+vals[1]
        g = 0
        for v in allv: g = math.gcd(g, v)
        mn0 = min((abs(v) for v in vals[0]), default=None); mn1 = min((abs(v) for v in vals[1]), default=None)
        res = {p: sorted(set((v//g) % p for v in allv)) if g else None for p in (3, 5, 7, 11, 13)}
        P('='*80)
        P('w', w, 'm', m, 'E', E, 'D', ci['D'], factorint(ci['D']), 'contenu', ci['content'])
        P('  Cl', ci['cyc'], 'coord', ci['coord'], 'ordre', ci['order'], 'genre', ci['genus'], 'chi_p', ci['chars'])
        P('  reversible', reversible(w), 'miroir', mirror(w), 'long', len(w), 'max', max(w), 'somme', sum(w), 'palindrome_rot', any(w[i:]+w[:i] == tuple(reversed(w[i:]+w[:i])) for i in range(len(w))))
        P('  bande: sommets/periode', nv, 'admissibles', nadm)
        P('  couche0: n=%d min|d2|=%s ; couche1 (|j|<=60): n=%d min|d2|=%s ; pgcd=%d ; residus d2/pgcd mod p: %s' % (len(vals[0]), mn0, len(vals[1]), mn1, g, res))
        P('  sols H:', H_soils(w))
    out.close()
