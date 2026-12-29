"""(i) K0 rho(g) K0^{-1} = +-rho(W g W) (symbolique, generateurs) ;
(ii) d2(c) = K * Q_E(e,N) * [t^2]( kappa_M(u) - cr(u[c]_q, u[c']_q ; X+, X-) ),
X+- points fixes de P = rho(h)K0 (= u[xi_pm]_q), kappa_M = multiplicateur de M = P - I.
Verification numerique haute precision (mpmath, derivees par mp.taylor)."""
import os, pickle, random
import sympy as sp
import mpmath as mp
from fractions import Fraction as Fr
from qlib import lib, HERE
u = sp.symbols('u', positive=True)
dl = u - 1/u
K0 = sp.Matrix([[dl, 1], [1, -dl]]); rT = sp.Matrix([[u, 1], [0, 1/u]]); rS = sp.Matrix([[0, -1], [1, 0]])
rTi = rT.inv(); rSi = rS.inv()
rWTW = rS*rTi*rSi  # rho((1,0;1,1)) = rho(S T^-1 S^-1)
print('(i) K0 rho(T) K0^-1 - rho(WTW) =', sp.simplify(K0*rT*K0.inv() - rWTW).tolist(),
      ' ; K0 rho(S) K0^-1 + rho(S) =', sp.simplify(K0*rS*K0.inv() + rS).tolist(), ' ; K0^2 =', sp.simplify(K0*K0).tolist())

mp.mp.dps = 60
E = (-575, -232, -518, -209); m = 28
Ml = lib.Mof(E)
def Mnum(uu): return [[Ml[i][j].ev(uu) for j in (0, 1)] for i in (0, 1)]
def qrat(x, q):
    def qi(n): return sum(q**i for i in range(n)) if n >= 0 else -q**n*qi(-n)
    n = x.numerator // x.denominator; y = x - n
    if y == 0: return qi(n)
    return q**n*(-1/(q*qrat(-1/y, q))) + qi(n)
def fixed(uu):
    Mn = Mnum(uu); a, b, c, d = Mn[0][0], Mn[0][1], Mn[1][0], Mn[1][1]
    D = mp.sqrt((d-a)**2 + 4*b*c)
    Xp = (a-d + D)/(2*c); Xm = (a-d - D)/(2*c)  # Xp ~ xi+ (=1.11 a u=1 ?)
    if Xp < Xm: Xp, Xm = Xm, Xp
    mup = c*Xp + d; mum = c*Xm + d  # valeurs propres de M sur (X,1)
    return Xp, Xm, mup, mum
def cr(x1, x2, x3, x4): return (x1-x3)*(x2-x4)/((x1-x4)*(x2-x3))
def G(t, c, cp):
    uu = mp.e**t; q = uu*uu
    x = uu*qrat(c, q); xp = uu*qrat(cp, q)
    Xp, Xm, mup, mum = fixed(uu)
    kM = mup/mum   # x' = M x  <=>  cr(x,x';X+,X-) = mu+/mu-  (G0=0 verifie ci-dessous)
    return kM - cr(x, xp, Xp, Xm)
def QE(e, N): return 518*e*e - 366*e*N - 232*N*N   # E21 x^2 + (E22-E11) x - E12, homogeneise
g, V = pickle.load(open(os.path.join(HERE, '../C/vals_1_9_11_2_2_1000.pkl'), 'rb'))
random.seed(3); S = random.sample(V, 25)
ratios = []
for d2, e, N, (a, b) in S:
    co = mp.taylor(lambda t: G(t, Fr(e, N), Fr(a, b)), 0, 2)
    r = d2/(QE(e, N)*co[2])
    ratios.append(r)
    print(e, N, a, b, 'd2=', d2, ' G0,G1=', mp.nstr(co[0], 3), mp.nstr(co[1], 3), ' d2/(Q_E*G2)=', mp.nstr(r, 20))
print('dispersion des rapports :', mp.nstr(max(ratios)-min(ratios), 5))
Xp, Xm, mup, mum = fixed(mp.mpf(1))
print('a u=1 : X+ =', mp.nstr(Xp, 15), 'X- =', mp.nstr(Xm, 15), ' mu+ =', mp.nstr(mup, 15), 'mu- =', mp.nstr(mum, 15))
