"""Test negatif : kappa3 vs sommes 'phase de Chern-Simons' sum_k |tau_k|^2 exp(2 pi i r k^2 a*/c)."""
import numpy as np
from phlib import *
for c in (41,53,61):
    k=np.arange(1,c); rows=[]; y=[]; yJ=[]
    for a in range(1,c):
        if gcd(a,c)!=1: continue
        ai=pow(a,-1,c)
        A=1/(np.sin(np.pi*k/c)**2*np.sin(np.pi*k*a/c)**2)
        feats=[]
        for r in (1,2,4):
            for q in (a,ai):
                ph=2*np.pi*r*k*k*q/c
                feats+= [np.sum(A*np.sin(ph)),np.sum(A*np.cos(ph))]
        feats+=[np.sum(1/np.tan(np.pi*k/c)/np.tan(np.pi*k*a/c)),1.0]
        rows.append(feats); y.append(float(k3S(a,c))); yJ.append(float(k3J(a,c)))
    X=np.array(rows)
    for nm,t in (('k3S',y),('k3J',yJ)):
        t=np.array(t); sol=np.linalg.lstsq(X,t,rcond=None)[0]
        print(c,nm,'rang',np.linalg.matrix_rank(X),'/',X.shape,' residu rel. max %.3g'%(np.max(np.abs(X@sol-t))/np.max(np.abs(t))))
