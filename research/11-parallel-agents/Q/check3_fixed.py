"""Les points fixes de P(u)=rho(h)K0 (donc de M=P-I) sont-ils u[xi_pm]_q (q=u^2) ?
xi_pm = points fixes de E (irrationnels quadratiques). Evaluation numerique (mpmath) a u reel."""
import sys
import mpmath as mp
from qlib import lib
mp.mp.dps = 80
E = (-575, -232, -518, -209)
P = lib.Mof(E); P[0][0] = P[0][0] + lib.ONE; P[1][1] = P[1][1] + lib.ONE

def qrat_num(x_frac_cf, q):
    """[x]_q a partir de la fraction continue reguliere [a0;a1,...] (formule MGO via matrices).
    On utilise [x+1]=q[x]+1, [-1/x]=-1/(q[x]) : x = a0 + 1/y = a0 - 1/(-y)."""
    # evaluation de l'arriere vers l'avant : val = [y]_q de la queue
    a = x_frac_cf
    val = mp.inf
    for k in range(len(a)-1, -1, -1):
        # x = a_k + 1/y ; [1/y]_q = [ -1/(-y) ]_q = -1/(q[-y]_q) ; [-y]_q = -q^{-1}[y]_{q^{-1}} : evite ;
        # on passe plutot par les matrices MGO : x -> a + 1/x  ~  T^a W ; on code avec y=[y]_q pour q et 1/q alternes
        pass
    raise NotImplementedError

def cf(x, n):
    out = []
    for _ in range(n):
        a = int(mp.floor(x)); out.append(a); x = x - a
        if x == 0: break
        x = 1/x
    return out

def qrat_from_frac(p, r, q):
    """[p/r]_q par la recurrence de qlib en arithmetique mpmath."""
    from fractions import Fraction as Fr
    def qi(n):
        return sum(q**i for i in range(n)) if n >= 0 else -q**n*qi(-n)
    def rec(x):
        n = x.numerator // x.denominator; y = x - n
        if y == 0: return qi(n)
        return q**n*(-1/(q*rec(-1/y))) + qi(n)
    return rec(Fr(p, r))

def convergents(a):
    p0, p1, q0, q1 = 1, a[0], 0, 1
    yield p1, q1
    for t in a[1:]:
        p0, p1 = p1, t*p1 + p0; q0, q1 = q1, t*q1 + q0
        yield p1, q1

disc = mp.mpf(366)**2 + 4*518*232
xis = [(366 + mp.sqrt(disc))/(2*518), (366 - mp.sqrt(disc))/(2*518)]
sys.setrecursionlimit(100000)
for u in [mp.mpf('0.95'), mp.mpf('0.8'), mp.mpf('0.5')]:
    q = u*u
    Pn = [[P[i][j].ev(u) for j in (0, 1)] for i in (0, 1)]
    a_, b_, c_, d_ = Pn[0][0], Pn[0][1], Pn[1][0], Pn[1][1]
    # c x^2 + (d-a) x - b = 0
    D = (d_-a_)**2 + 4*b_*c_
    fps = sorted([(a_-d_ + mp.sqrt(D))/(2*c_), (a_-d_ - mp.sqrt(D))/(2*c_)])
    print('u =', mp.nstr(u, 3), ' points fixes de P :', [mp.nstr(t, 15) for t in fps])
    for xi in xis:
        a = cf(xi, 40)
        vals = [qrat_from_frac(p, r, q) for p, r in list(convergents(a))[-3:]]
        print('   xi=%s  u[xi]_q ~ %s (conv. %s)   [xi]_q ~ %s' % (mp.nstr(xi, 10), mp.nstr(u*vals[-1], 15),
              mp.nstr(u*(vals[-1]-vals[-2]), 3), mp.nstr(vals[-1], 15)))
