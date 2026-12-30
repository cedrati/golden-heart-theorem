# Q2a : invariants de paire (X,G) des pompes neutres de trace 34 : tau = tr(XG), kappa = tr(G X G^-1 X^-1),
# pour le temoin (niveau 0 et autres) et pour les jumelles ; insertions de blocs de trace 34 a toutes positions.
import sys,math,itertools,collections; sys.path.insert(0,'.')
from w2lib import *
sys.path.insert(0,'../PU'); from pumpcore import G2of, seq
from fractions import Fraction as Fr
Vs=set()
for ell in (2,4,6):
    for v in itertools.product(range(1,13),repeat=ell):
        if (lambda M:M[0]+M[3])(Mw(v))==34: Vs.add(v)
def tr(A): return A[0]+A[3]
def run(f,maxpairs,levfilter=None):
    L=[tuple(map(int,l.split())) for l in open('../S2/small_%s.txt'%f)]
    L=sorted(L)[:maxpairs] if levfilter is None else sorted(x for x in L if x[2]==levfilter)[:maxpairs]
    out=collections.defaultdict(set); blocks=collections.Counter()
    for n,Y,dd in L:
        u=cf(Y,n); g=gamb(n,Y); r=rofg(g); X=EnY(n,Y)
        for i in range(len(u)+1):
            for V in Vs:
                G=mul(mul(Mw(u[:i]),Mw(V)),inv(Mw(u[:i])))
                if G2of(G,Fr(r,28)) is None: continue
                vals,_,neg=seq(g,G,4)
                if neg or len(set(vals))>1: continue
                tau=tr(mul(X,G)); kap=tr(mul(mul(G,X),mul(inv(G),inv(X))))
                out[dd//240].add((tau,kap)); blocks[tuple(sorted(set([tuple(V[k:]+V[:k]) for k in range(len(V))])))[0]]+=1
    return out,blocks
for f,mp,lf in [('1-1-1-2-1-2-1-2-6_1000000000',40,0),('1-1-1-2-1-2-1-2-6_1000000000',300,None),('1-9-11-2-2_100000000000',400,None)]:
    out,bl=run(f,mp,lf)
    print(f,'filtre niveau',lf,' blocs',dict(bl))
    allk=collections.Counter(k for s in out.values() for t,k in s)
    print('   kappa (tr commutateur) -> nb de niveaux:',sorted(allk.items())[:12])
    for k in sorted(out,key=abs)[:8]: print('   niveau',k,'(tau,kappa):',sorted(out[k])[:6])
