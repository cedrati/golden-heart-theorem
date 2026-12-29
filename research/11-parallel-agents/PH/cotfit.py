import numpy as np
from phlib import *
from math import gcd
for c in (31,37,41,53):
    rows=[];y=[]
    k=np.arange(1,c)
    for a in range(1,c):
        if gcd(a,c)!=1: continue
        x=np.pi*k/c; z=np.pi*k*a/c
        ct=1/np.tan(x); cz=1/np.tan(z); s2=1/np.sin(x)**2; z2=1/np.sin(z)**2
        rows.append([np.sum(ct*cz*z2),np.sum(ct*cz*s2),np.sum(ct*cz)])
        y.append(float(S13i(a,c)))
    X=np.array(rows); y=np.array(y)
    sol=np.linalg.lstsq(X,y,rcond=None)[0]; print(c,'S13 coeffs',sol*c**3, 'res',np.max(np.abs(X@sol-y)))
