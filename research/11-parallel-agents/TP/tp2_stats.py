"""TP2 : statistiques a un, deux et trois points (liste fixee avant calcul, cf. REPORT §0-1).
s = d2*signe(n) (E-invariant), r = s/(2|n|), rho = r/mediane|r| (normalisation d'echelle), sigma = signe(s).
theta dans [-1/2,1/2) : phase de l'orbite (E-invariante mod 1).
 S1 (1 pt)  : mediane|r| ; P(|r|<0.02) ; P(s>0) ; KS entre lois de |rho| (normalisees) vs jumelles
 S2 (2 pts) : c2 = <sigma_i sigma_{i+1}> dans l'ordre de |n| ; correlation de Spearman de log|rho| voisins
 S3 (2 pts) : diffraction en theta, |F_w(k)|^2/N, k=1..4, w = sigma et w = 1{|rho|<0.5}
 S4 (3 pts) : bispectre en theta, b(k1,k2) = Re[F(k1)F(k2)conj F(k1+k2)] / N^{3/2}, (1,1),(1,2) ; phase
 S5 (3 pts) : c3 = <sigma_i sigma_{i+1} sigma_{i+2}> dans l'ordre de |n|
 Erreurs-types : bootstrap (60 tirages)."""
import os, sys, glob
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
N = int(float(sys.argv[1])) if len(sys.argv) > 1 else 10**8
CASES = [('twins', 2), ('witness', 1), ('c1835', 1), ('cousin', 2), ('twins', 1), ('twins', 3)]
rng = np.random.default_rng(1)

def stats(n, s, th):
    o = np.argsort(np.abs(n), kind='stable'); n, s, th = n[o], s[o], th[o]
    r = s/(2.0*np.abs(n)); med = np.median(np.abs(r)); rho = r/med; sg = np.sign(s)
    out = {}
    out['S1.med|r|'] = med; out['S1.P|r|<.02'] = np.mean(np.abs(r) < .02); out['S1.P(s>0)'] = np.mean(s > 0)
    out['S1.P|rho|<.01'] = np.mean(np.abs(rho) < .01)
    out['S2.c2'] = np.mean(sg[1:]*sg[:-1])
    la = np.log(np.abs(rho) + 1e-300); ra = np.argsort(np.argsort(la)).astype(float)
    out['S2.spear'] = np.corrcoef(ra[1:], ra[:-1])[0, 1]
    out['S5.c3'] = np.mean(sg[2:]*sg[1:-1]*sg[:-2])
    M = len(s)
    for wn, w in (('sg', sg), ('small', (np.abs(rho) < .5).astype(float))):
        w = w - (w.mean() if wn == 'small' else 0)
        F = {k: np.sum(w*np.exp(2j*np.pi*k*th)) for k in range(1, 6)}
        for k in range(1, 5): out['S3.%s|F%d|2' % (wn, k)] = abs(F[k])**2/M
        for k1, k2 in ((1, 1), (1, 2)):
            B = F[k1]*F[k2]*np.conj(F[k1 + k2])
            out['S4.%s.b%d%d' % (wn, k1, k2)] = B.real/M**1.5
    return out

if __name__ == '__main__':
    res = {}
    for name, tt in CASES:
        D = np.load(os.path.join(HERE, 'tp1_%s_t%d_%d.npz' % (name, tt, N)))
        n, s, th = D['n'], D['d2']*np.sign(D['n']), D['theta']
        base = stats(n, s, th)
        boot = [stats(n[i], s[i], th[i]) for i in (rng.integers(0, len(n), len(n)) for _ in range(60))]
        se = {k: np.std([b[k] for b in boot]) for k in base}
        res[(name, tt)] = (base, se)
    keys = list(res[CASES[0]][0])
    print('N = %g ; colonnes : %s' % (N, ['%s t%d' % c for c in CASES]))
    for k in keys:
        row = ['%9.4f(%.4f)' % (res[c][0][k], res[c][1][k]) for c in CASES]
        tw, tse = res[('twins', 2)][0][k], res[('twins', 2)][1][k]
        fert = [res[c][0][k] for c in CASES[1:4]]; fse = max(res[c][1][k] for c in CASES[1:4])
        lo, hi = min(fert), max(fert); gap = max(lo - tw, tw - hi, 0); se = max(tse, fse)
        verdict = 'SEPARE' if gap > 3*se else ('dans [min,max] fertile' if lo <= tw <= hi else 'hors, < 3 e.t.')
        print('%-16s %s  -> %s' % (k, ' '.join(row), verdict))
