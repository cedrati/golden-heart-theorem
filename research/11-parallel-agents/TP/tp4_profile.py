"""TP4 : profil en theta (diffraction 'en clair').  Pour chaque classe : moyenne du signe de s et frequence des
petites valeurs (|rho| < 0.5) dans 12 tranches de theta ; puis les phases de F_sg(k) ramenees a une origine
commune (translation fixee par F_sg(1) reel positif) : la phase de F(2), F(3) est alors un invariant (3 points)."""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
N = int(float(sys.argv[1])) if len(sys.argv) > 1 else 10**8
CASES = [('twins', 2), ('witness', 1), ('c1835', 1), ('cousin', 2), ('twins', 1), ('twins', 3)]
for name, tt in CASES:
    D = np.load(os.path.join(HERE, 'tp1_%s_t%d_%d.npz' % (name, tt, N)))
    n, th = D['n'], D['theta']; s = D['d2']*np.sign(n); r = s/(2.0*np.abs(n)); rho = r/np.median(np.abs(r))
    sg = np.sign(s); idx = np.clip(((th + .5)*12).astype(int), 0, 11)
    ms = [sg[idx == b].mean() for b in range(12)]; mp = [np.mean(np.abs(rho[idx == b]) < .5) for b in range(12)]
    F = {k: np.mean(sg*np.exp(2j*np.pi*k*th)) for k in range(1, 7)}
    c = np.angle(F[1])            # translation theta -> theta + c/(2 pi) rend F(1) reel
    ph = {k: np.angle(F[k]*np.exp(-1j*k*c))/np.pi for k in range(2, 7)}
    print('%-8s t=+-%d  <signe> par tranche : %s' % (name, tt, ' '.join('%+.2f' % x for x in ms)))
    print('                 P(|rho|<.5) par tranche : %s' % ' '.join('%.2f' % x for x in mp))
    print('                 |F(k)| k=1..6 : %s ; phases invariantes arg F(k)/pi (origine F(1)>0), k=2..6 : %s'
          % (' '.join('%.3f' % abs(F[k]) for k in range(1, 7)), ' '.join('%+.2f' % ph[k] for k in range(2, 7))))
