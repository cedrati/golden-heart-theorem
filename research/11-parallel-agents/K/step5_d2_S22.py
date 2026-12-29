"""Etape 5 : formule close  d2(c) = sgn(B_21) [30 n^2 [S22(b_B,n) - S22(a_A,n)] - 2n + 2/n],
n = s (determinant commun), A = (a_A,.;n,.), B = (b_B,.;n,.) (colonnes ramenees a n>0).
Verification exacte : jumelles (pkl, |d2| et signe via D_c) et classes fertiles (sols => d2=0).
S22 calcule en entiers : 36 c^4 S22(a,c) = sum_j (6r^2-6rc+c^2)(6s^2-6sc+c^2), r=j, s=aj mod c."""
from klib import *
from step1_identity import setup, AB
from step3_kappa import d2_from_D
from fractions import Fraction as F
from math import gcd
import pickle, random, os, sys
def S22i(a,c):
    tot=0
    for j in range(c):
        s=(a*j)%c; tot+=(6*j*j-6*j*c+c*c)*(6*s*s-6*s*c+c*c)
    return F(tot,36*c**4)
def col(g):
    a,c=g[0],g[2]
    return (-a,-c) if c<0 else (a,c)
def d2formula(A,B):
    a,n=col(A); b,n2=col(B); assert n==n2
    sg=1 if B[2]>0 else -1   # n signe = Sigma_B(1) = B_21
    return sg*(30*n*n*(S22i(b%n,n)-S22i(a%n,n)) - 2*n + F(2,n))
if __name__=='__main__':
    HERE=os.path.dirname(os.path.abspath(__file__))
    for w in [(1,3,3),(1,2,2),(3,3,3),(1,1,7)]:
        E,m,M,h=setup(w); tot=bad=0; zs=0
        for N in range(1,25):
            for e in range(-3*N,3*N+1):
                if gcd(e,N)!=1: continue
                r=AB(E,m,h,e,N)
                if r is None: continue
                cp,A,B=r; D=Sig(B)-U*Jw(A); f=d2formula(A,B)
                tot+=1; bad+= f!=d2_from_D(D); zs+= D.iszero() and f==0
        print(w,'c',tot,'desaccords',bad,'sols avec d2=0',zs,flush=True)
    g,V=pickle.load(open(os.path.join(HERE,'../C/vals_1_9_11_2_2_1000.pkl'),'rb'))
    E,m,M,h=setup((1,9,11,2,2)); random.seed(2); bad=0; badabs=0; k=0
    small=[x for x in V if x[2]<=60]
    for v,e,N,_ in random.sample(small,min(60,len(small))):
        cp,A,B=AB(E,m,h,e,N)
        f=d2formula(A,B); D=Sig(B)-U*Jw(A)
        bad+= f!=d2_from_D(D); badabs+= abs(f)!=abs(v); k+=1
    print('jumelles',k,'c (N<=60): desaccords avec D_c :',bad,' avec |d2| du pkl :',badabs,flush=True)
