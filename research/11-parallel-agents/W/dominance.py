"""Test negatif/positif : dans d2 = T1+T2+T3 (T1=m(-1)^k Psi(c'_k), T2=-m Psi(c), T3=Qred), un terme domine-t-il les deux autres ?
Si |Ti| > |Tj|+|Tk| alors d2 != 0. Comparaison jumelles / fertiles (N<=Nmax)."""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from wlib import *
from strip import split
def run(w, m, Nmax):
    E = Eof(w); Yh = Yh_matrix(E); tot = dom = 0; zeros = 0; ratio = []
    for N in range(1, Nmax+1):
        for e in range(-4*N, 4*N+1):
            if math.gcd(e, N) != 1: continue
            a = (E[0]-1)*e + E[1]*N; b = E[2]*e + (E[3]-1)*N
            if a % m or b % m or math.gcd(a//m, b//m) != 1 or b == 0: continue
            d = split(E, m, w, e, N, Yh); T = sorted([abs(d['rest']), abs(d['mPc']), abs(d['Qred'])])
            tot += 1; dom += T[2] > T[0]+T[1]; zeros += d['d2'] == 0
            ratio.append(float(abs(d['d2'])/T[2]))
    ratio.sort()
    return tot, dom, zeros, ratio[:3]
for w, m in [((1,9,11,2,2),28),((1,2,2,11,9),28),((1,4,8,3,5),28),((2,2,5,5,5),28),((1,1,1,2,1,2,1,2,6),28),((1,5,3,8,4),28)]:
    print(w, 'admissibles, domines, zeros, plus petits |d2|/max|Ti| :', run(w, m, int(sys.argv[1])), flush=True)
