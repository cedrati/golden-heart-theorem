"""AR : BHK vectorise (numpy, flottant) pour balayer des boites de points (z, Y)."""
import numpy as np
def A_vec(h, k):
    h = np.asarray(h, dtype=np.int64); k = np.asarray(k, dtype=np.int64)
    s = np.where(h < 0, -1.0, 1.0)
    a = k.copy(); b = np.mod(np.abs(h), k)
    tot = np.zeros(h.shape)
    while True:
        m = b != 0
        if not m.any(): break
        bb = np.where(m, b, 1).astype(float); aa = a.astype(float)
        ph = -(bb**3/aa + aa**3/bb)/120.0 + bb*aa/24.0 - 1.0/(40.0*bb*aa)
        tot += np.where(m, s*ph, 0.0)
        a, b = np.where(m, b, a), np.where(m, np.mod(a, np.where(m, b, 1)), 0)
        s = -s
    return tot
def d2_vec(Q, z, Y):
    z = np.asarray(z, dtype=np.int64); Y = np.asarray(Y, dtype=np.int64)
    zf = z.astype(float); Yf = Y.astype(float)
    return 1120.0*(A_vec(z, 14*Y) - A_vec(14*z, Y)) - 25610.0*zf**3/Yf + Q[0]*zf*zf + Q[1]*zf*Yf + Q[2]*Yf*Yf
