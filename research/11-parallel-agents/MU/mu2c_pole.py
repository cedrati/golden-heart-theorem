"""MU2c : au point non admissible x = 1/14, ajustement Re F~(x+it) = A/t + B log t + C + D t (moindres carres).
Prediction du residu : seul E~(14 tau) a un pole notable : A = -zeta(4)/(2 pi * 14) (+ 196*14 zeta(4)/(2 pi 196^4), negligeable)."""
import numpy as np
from fractions import Fraction as Fr
from math import pi, log
import mu2_radial as M   # recalcule (a)-(c) a l'import ; c'est voulu (meme tableau sigma)
x = Fr(1, 14)
ts = [4e-4, 3e-4, 2.5e-4, 2e-4, 1.5e-4, 1.2e-4, 1e-4]
ys = [(196*M.Etil(x, t, Fr(1, 14)) - M.Etil(x, t, Fr(14))).real for t in ts]
A = np.array([[1/t, log(t), 1, t] for t in ts])
co = np.linalg.lstsq(A, np.array(ys), rcond=None)[0]
z4 = pi**4/90
print('fit A/t + B log t + C + D t :', co)
print('A predit =', -z4/(2*pi*14) + 196*14*z4/(2*pi*196**4))
