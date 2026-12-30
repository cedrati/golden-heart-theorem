"""TP3 : decomposer r = d2*signe(n)/(2|n|) en une partie lisse de classe et une partie oscillante universelle.
d2 = 1120[A(z,14Y) - A(14z,Y)] + P_cl(z,Y),   P_cl = Q_cl(z,Y) - 25610 z^3/Y  (AR/arlib).
  r_lis = P_cl*signe(n)/(2|n|)  : fonction LISSE de la direction x = z/Y (rapport cubique/quadratique, partie "2 points")
  r_osc = 1120[...]*signe(n)/(2|n|) : la partie Dedekind cubique, la meme fonction H pour toutes les classes.
Questions : (1) la loi de r_osc est-elle la meme pour toutes les classes (statistiques a 1, 2, 3 points) ?
(2) un modele de convolution "r_osc independant de r_lis" reproduit-il P(|r| < eps) (le facteur 9) ?"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'GAP'))
from gaplib import info
from arvec import A_vec
N = int(float(sys.argv[1])) if len(sys.argv) > 1 else 10**7
CASES = [('twins', 2), ('witness', 1), ('c1835', 1), ('cousin', 2), ('twins', 1), ('twins', 3)]
rng = np.random.default_rng(2)
print('N = %g' % N)
for name, tt in CASES:
    I = info(name); Q = I['Q']
    D = np.load(os.path.join(HERE, 'tp1_%s_t%d_%d.npz' % (name, tt, N)))
    z, Y, n, th = D['z'], D['Y'], D['n'], D['theta']
    zf, Yf = z.astype(float), Y.astype(float); sg = np.sign(n); an = np.abs(n).astype(float)
    osc = 1120.0*(A_vec(z, 14*Y) - A_vec(14*z, Y))
    P = Q[0]*zf*zf + Q[1]*zf*Yf + Q[2]*Yf*Yf - 25610.0*zf**3/Yf
    d = osc + P
    assert np.max(np.abs(d - D['d2'])) < 1e-6*np.max(np.abs(d)) + 1
    ro, rl, r = osc*sg/(2*an), P*sg/(2*an), d*sg/(2*an)
    # partie lisse : est-ce une fonction de theta ? (correlation avec une moyenne par 200 tranches de theta)
    bins = np.linspace(-.5, .5, 201); idx = np.clip(np.digitize(th, bins) - 1, 0, 199)
    def explained(v):
        m = np.bincount(idx, v, 200)/np.maximum(np.bincount(idx, None, 200), 1)
        return 1 - np.var(v - m[idx])/np.var(v)
    eps = .02
    obs = np.mean(np.abs(r) < eps)
    # modele : r_osc tire independamment (permutation) de r_lis
    perm = np.mean([np.mean(np.abs(rl + rng.permutation(ro)) < eps) for _ in range(20)])
    q = np.percentile
    print('%-8s t=+-%d : |r_lis| med %.2f [q10 %.2f, q90 %.2f] ; r_osc : med %.3f, IQR %.2f, q05/q95 %.2f/%.2f ; '
          'part de variance de r_lis expliquee par theta %.3f, de r_osc %.3f ; corr(r_lis,r_osc) %.3f ; '
          'P(|r|<.02) obs %.4f, modele independant %.4f'
          % (name, tt, np.median(np.abs(rl)), q(np.abs(rl), 10), q(np.abs(rl), 90), np.median(ro), q(ro, 75) - q(ro, 25),
             q(ro, 5), q(ro, 95), explained(rl), explained(ro), np.corrcoef(rl, ro)[0, 1], obs, perm))
