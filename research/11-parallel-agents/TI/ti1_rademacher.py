"""TI step 1: Rademacher Phi / Psi for E^2 of every class (exact, Fractions).
Phi(A) = b/d (c=0), (a+d)/c - 12 sign(c) s(d,|c|) (c!=0)   [Rademacher, Rademacher-Grosswald ch. 4]
Psi(A) = Phi(A) - 3 sign(c(a+d))  (Rademacher symbol, conjugacy class function on SL2(Z))
Ghys (ICM 2006, "Knots and dynamics"): lk(modular knot of A, trefoil) = Psi(A) for hyperbolic A.
Checks on known examples first. Output ti1_rademacher.txt and ti1_values.tsv."""
from fractions import Fraction as Fr
import os, random
HERE = os.path.dirname(os.path.abspath(__file__))
def ded(h, k):
    """Dedekind sum s(h,k), k>0, gcd=1, via reciprocity (exact)."""
    h %= k; sgn = 1; acc = Fr(0)
    while k > 1 and h != 0:
        # s(h,k) = -s(k,h) + (h/k + k/h + 1/(hk))/12 - 1/4
        acc += sgn * (Fr(h, k) + Fr(k, h) + Fr(1, h*k)) / 12 - sgn * Fr(1, 4)
        sgn = -sgn; h, k = k % h, h
    return acc
def ded_naive(h, k):
    def saw(x):
        x = Fr(x); f = x.numerator // x.denominator
        return Fr(0) if x == f else x - f - Fr(1, 2)
    return sum(saw(Fr(r, k)) * saw(Fr(h*r, k)) for r in range(1, k))
def sgn(x): return (x > 0) - (x < 0)
def Phi(A):
    a, b, c, d = A
    if c == 0: return Fr(b, d)
    return Fr(a + d, c) - 12 * sgn(c) * ded(d, abs(c))
def Psi(A):
    a, b, c, d = A
    return Phi(A) - 3 * sgn(c * (a + d))
def mul(A, B): return (A[0]*B[0]+A[1]*B[2], A[0]*B[1]+A[1]*B[3], A[2]*B[0]+A[3]*B[2], A[2]*B[1]+A[3]*B[3])
def inv(A): return (A[3], -A[1], -A[2], A[0])
R = (1, 1, 0, 1); L = (1, 0, 1, 1); I = (1, 0, 0, 1)
def pw(A, k):
    X = I
    for _ in range(abs(k)): X = mul(X, A if k > 0 else inv(A))
    return X
def E0(w):
    M = I
    for c in w: M = mul(M, (c, 1, 1, 0))
    return tuple(-x for x in M)
if __name__ == '__main__':
    out = []; P = lambda *a: out.append(' '.join(map(str, a)))
    P('# checks')
    random.seed(1)
    ok = all(ded(h, k) == ded_naive(h, k) for k in range(2, 60) for h in range(1, k) if __import__('math').gcd(h, k) == 1)
    P('Dedekind reciprocity vs naive, k<60:', ok)
    P('Phi(R)=', Phi(R), '(expect 1)  Phi(S)=', Phi((0, -1, 1, 0)), '(expect 0)')
    for (a, b) in [(1, 1), (2, 1), (1, 2), (5, 3), (3, 7)]:
        P('Psi(R^%dL^%d) =' % (a, b), Psi(mul(pw(R, a), pw(L, b))), ' expect a-b =', a - b)
    # general alternating sum check + conjugacy invariance + quasimorphism homogeneity on random words
    bad = 0
    for _ in range(300):
        n = random.randint(1, 4); ex = [random.randint(1, 6) for _ in range(2*n)]
        A = I
        for i, e in enumerate(ex): A = mul(A, pw(R if i % 2 == 0 else L, e))
        alt = sum(e if i % 2 == 0 else -e for i, e in enumerate(ex))
        g = mul(pw(R, random.randint(-3, 3)), pw(L, random.randint(-3, 3)))
        B = mul(mul(g, A), inv(g))
        if not (Psi(A) == alt == Psi(B) and Psi(inv(A)) == -alt and Psi(mul(A, A)) == 2*alt): bad += 1
        J = (1, 0, 0, -1); C = mul(mul(J, A), J)       # orientation reversal (det -1 conjugation)
        if Psi(C) != -alt: bad += 1
    P('random RL words: Psi = alternating sum, conj-invariant, Psi(A^-1)=-Psi, Psi(A^2)=2Psi, Psi(JAJ)=-Psi; failures:', bad)
    # classes
    rows = [x.rstrip('\n').split('\t') for x in open(os.path.join(HERE, '../X/scan_all.tsv'))][1:]
    tsv = open(os.path.join(HERE, 'ti1_values.tsv'), 'w'); tsv.write('m\tword\tstatus\ttrE\ttrE2\tPhi(E2)\tPsi(E2)\tPsi(-E2)\n')
    from collections import Counter
    C = Counter()
    for r in rows:
        m = int(r[0]); w = tuple(map(int, r[1].split())); st = r[2]
        E = E0(w); E2 = mul(E, E)
        assert E[0]*E[3]-E[1]*E[2] == -1
        ps = Psi(E2); ps2 = Psi(tuple(-x for x in E2))
        C[(st, ps, ps2)] += 1
        tsv.write('%d\t%s\t%s\t%d\t%d\t%s\t%s\t%s\n' % (m, r[1], st, E[0]+E[3], E2[0]+E2[3], Phi(E2), ps, ps2))
    P('# all 1309 classes: Counter of (status, Psi(E^2), Psi(-E^2))')
    for k, v in sorted(C.items(), key=str): P(k, v)
    open(os.path.join(HERE, 'ti1_rademacher.txt'), 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
