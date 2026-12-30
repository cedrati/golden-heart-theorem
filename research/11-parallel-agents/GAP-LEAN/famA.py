from r3 import *
from fractions import Fraction as Fr
def qm(A, B): return [[A[i][0]*B[0][j]+A[i][1]*B[1][j] for j in range(2)] for i in range(2)]
def qinv(M):
    d = Fr(M[0][0]*M[1][1]-M[0][1]*M[1][0]); return [[M[1][1]/d, -M[0][1]/d], [-M[1][0]/d, M[0][0]/d]]
g = [[-4060, -29369], [569, 4116]]
g2 = qm(g, g)
Vc = [[1, -101], [0, 1]]; Dg = [[14, 0], [0, 1]]
C = qm(qinv(Vc), Dg)   # f = C (z,Y)
Gf = qm(C, qm(g, qinv(C))); G2 = qm(Gf, Gf)
P = [[Fr(E[0][0]-1, 28), Fr(E[0][1], 28)], [Fr(E[1][0], 28), Fr(E[1][1]-1, 28)]]
G2p = qm(P, qm(G2, qinv(P))); Gp = qm(P, qm(Gf, qinv(P)))
print('Gf', Gf); print('G2', G2); print('Gp', Gp); print('G2p', G2p)
def T_(A): return [[A[0][0], A[1][0]], [A[0][1], A[1][1]]]
G2i = [[int(x) for x in r] for r in G2]; G2pi = [[int(x) for x in r] for r in G2p]
RG = rep(word_of(G2i)); RGp = rep(word_of(G2pi))
Jm = [[rc(0), rc(-1)], [rc(1), rc(0)]]
B = mm(Jm, MH)
N = mm(T_(RGp), mm(B, RG))
Dl = [[rs(N[i][j], B[i][j]) for j in range(2)] for i in range(2)]
print('Delta', Dl)
print('B', B)
print('RG', RG); print('RGp', RGp)
