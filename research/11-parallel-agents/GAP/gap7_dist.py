"""GAP7 : loi de r = s/(2n) sur toute l'orbite (|n| <= 1e7), jumelles t=+-2 contre temoin t=+-1 et c1835 t=+-1.
Question : la rarete des petites valeurs chez les jumelles est-elle une depletion pres de r = 0 ?"""
import numpy as np
from gap4_cong import orbit_points
from gaplib import d2_vec
import sys
for name, tt in (('twins', 2), ('witness', 1), ('c1835', 1), ('twins', 1), ('twins', 3)):
    I, pts = orbit_points(name, 10**7, tt)
    z = np.array([p[0] for p in pts]); Y = np.array([p[1] for p in pts]); n = np.array([p[2] for p in pts])
    d = d2_vec(I['Q'], z, Y); s = d*np.sign(n); r = s/(2.0*np.abs(n))
    h, e = np.histogram(r, bins=[-1e9, -2, -1, -0.5, -0.2, -0.1, -0.05, -0.02, 0, 0.02, 0.05, 0.1, 0.2, 0.5, 1, 2, 1e9])
    print('%-8s t=+-%d : %d points ; |r| median %.3f ; frac |r|<0.02 : %.4f ; |r|<0.1 : %.4f ; |r|<0.5 : %.3f' %
          (name, tt, len(r), np.median(np.abs(r)), np.mean(np.abs(r) < 0.02), np.mean(np.abs(r) < 0.1), np.mean(np.abs(r) < 0.5)))
    print('    histogramme r (bornes -2,-1,-.5,-.2,-.1,-.05,-.02,0,.02,...,2) :', list(h))
