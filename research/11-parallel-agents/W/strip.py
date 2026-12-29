"""Renormalisation : on retire de Psi(c') les termes locaux de son prefixe commun avec le point fixe xi+ = [w w w ...].
d2 = m[(-1)^k Psi(c'_k) - Psi(c)] + Qred, Qred = Q + m*(somme des k premiers termes locaux de c' + leur partie minuscule) + tiny"""
import os, sys, pickle
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from wlib import *
def split(E, m, w, e, N, Yh):
    a = ((E[0]-1)*e + E[1]*N)//m; b = (E[2]*e + (E[3]-1)*N)//m
    if b < 0: a, b = -a, -b
    f = (e, N); fp = (a, b); F = (E[0]*e+E[1]*N, E[2]*e+E[3]*N)
    Q = det(mv(Yh, F), fp if (E[2]*e + (E[3]-1)*N) > 0 else (-a, -b)) + 2*det(f, fp if (E[2]*e + (E[3]-1)*N) > 0 else (-a, -b))
    tiny = -Fr(E[2], N*((E[2]*e + (E[3]-1)*N)//m))
    # CF of c'
    x = [a, b]; A = []
    while x[-1]:
        q = x[-2]//x[-1]; A.append(q); x.append(x[-2]-q*x[-1])
    n = len(A)-1; ww = list(w)*50
    k = 0
    while k < n and A[k] == ww[k]: k += 1      # prefixe commun (on garde au moins le dernier quotient)
    pre = Fr(0)
    for j in range(k):
        pre += (-1)**j * A[j]*(Fr(x[j]**2 + x[j]*x[j+2] + x[j+2]**2, 3) - Fr(5, 6)*x[j+1]**2) - Fr((-1)**j, x[j+1]*x[j+2])
    rest = (-1)**k * Psi_cf(x[k], x[k+1])
    Pc = Psi_cf(e, N)
    Qred = Q + m*pre + tiny
    return dict(d2=m*(rest - Pc) + Qred, k=k, A=A, rest=m*rest, mPc=-m*Pc, Qred=Qred, Q=Q)
if __name__ == '__main__':
    cases = [((1,9,11,2,2),28,(17,15)),((1,9,11,2,2),28,(-5,17)),((1,9,11,2,2),28,(-73,181)),((1,9,11,2,2),28,(53,27)),
             ((1,4,8,3,5),28,(6,5)),((1,5,3,8,4),28,(5,4)),((2,2,5,5,5),28,(5,2)),((2,2,5,5,5),28,(-5,26)),((1,1,1,2,1,2,1,2,6),28,(-2,11)),((1,1,1,2,1,2,1,2,6),28,(18,13))]
    for w, m, c in cases:
        E = Eof(w); Yh = Yh_matrix(E); d = split(E, m, w, *c, Yh)
        print(w, c, 'k=%d' % d['k'], 'cf(c\')=', d['A'], ' d2=%s  m(-1)^k Psi(c\'_k)=%.1f  -mPsi(c)=%.1f  Qred=%.1f  (Q=%.0f)' % (d['d2'], d['rest'], d['mPc'], d['Qred'], d['Q']))
