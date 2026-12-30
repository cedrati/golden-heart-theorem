"""TP5 : invariants 'trilineaires' des formes de classe (exact, Fraction).  Coordonnees (z,Y) de AR/GAP.
Formes : Q = Q_cl, N = forme E-invariante n(z,Y), QE = Q o E_zY, qE = QE - Q (cocycle de E).
Le produit triple de 3 formes binaires quadratiques (a,b,c) est det[[a,b,c],...] ; il est SL2-invariant
(l'action de SL2 sur les formes quadratiques est de determinant 1).  Le miroir (1,2,2,11,9) et (1,5,3,8,4) ont des
normalisations V_cl differentes de leurs partenaires : l'egalite des valeurs sert de test d'invariance.
Liste fixee d'avance : disc(Q), disc(N), B(Q,N) = 2ac'+2a'c-bb' (deux points) ; T = det(Q,N,qE), T' = det(Q,N,QE),
disc(qE), disc(J) ou J = jacobien (dQ/dz dN/dY - dQ/dY dN/dz)/... (trois points)."""
import os, sys
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'GAP'))
from gaplib import info, CLASSES
def det3(P, Q, R):
    return (P[0]*(Q[1]*R[2] - Q[2]*R[1]) - P[1]*(Q[0]*R[2] - Q[2]*R[0]) + P[2]*(Q[0]*R[1] - Q[1]*R[0]))
def comp(F, g):
    a, b, c = F; p, q, r, s = g   # F(p z + q Y, r z + s Y)
    return (a*p*p + b*p*r + c*r*r, 2*a*p*q + b*(p*s + q*r) + 2*c*r*s, a*q*q + b*q*s + c*s*s)
def disc(F): return F[1]**2 - 4*F[0]*F[2]
def B(F, G): return 2*F[0]*G[2] + 2*F[2]*G[0] - F[1]*G[1]
def jac(F, G):
    # J = F_z G_Y - F_Y G_z, F_z = 2a z + b Y, F_Y = b z + 2c Y
    a, b, c = F; A, Bq, C = G
    return (2*a*Bq - b*2*A, 2*a*2*C - 2*c*2*A, b*2*C - 2*c*Bq)
def fmt(x):
    x = Fr(x); return str(x.numerator) if x.denominator == 1 else '%d/%d' % (x.numerator, x.denominator)
for name in ['twins', 'mirror', 'witness', 'c1835', 'c1538', 'cousin']:
    I = info(name); Q = tuple(Fr(x) for x in I['Q']); N = tuple(Fr(x) for x in I['N']); E = I['EzY']
    QE = comp(Q, E); qE = tuple(QE[i] - Q[i] for i in range(3)); J = jac(Q, N)
    dE = E[0]*E[3] - E[1]*E[2]
    print('%-8s %-20s detE=%s disc(Q)=%s disc(N)=%s B(Q,N)=%s | disc(qE)=%s det(Q,N,qE)=%s det(Q,N,QE)=%s disc(J)=%s'
          % (name, CLASSES[name][0], fmt(dE), fmt(disc(Q)), fmt(disc(N)), fmt(B(Q, N)), fmt(disc(qE)),
             fmt(det3(Q, N, qE)), fmt(det3(Q, N, QE)), fmt(disc(J))))
    # invariant normalise : det(Q,N,qE)^2 / (disc(N)^? ...) : rapport adimensionnel avec B(N,N) = -disc(N)
    print('          rapports : B(Q,N)^2/(disc Q disc N) = %.6f ; det(Q,N,qE)/(disc N)^(3/2) = %.6g'
          % (float(B(Q, N)**2/(disc(Q)*disc(N))), float(det3(Q, N, qE))/abs(float(disc(N)))**1.5))
