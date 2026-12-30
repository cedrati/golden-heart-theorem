from fractions import Fraction as Fr
from math import gcd
import random, collections
from pulib import *
def gamb(n,Y):
    d=pow(Y,-1,n); return (Y,(Y*d-1)//n,n,d)
def Nmat(X,g): return mul((X[0]-1,X[1],X[2],X[3]-1),g)
def ratconj(N,G):   # N^-1 G N  (rational)
    a,b,c,d=N; D=a*d-b*c
    adj=(d,-b,-c,a); P=mul(mul(adj,G),N)
    return tuple(Fr(x,D) for x in P)
# familles
A=[1,1,10,1]; B=[10,1,1,1]
fams={'34':([0,1,2,2,1,1,1],[0,1,2,2,1,1,1]+[10,1,4]+[7,1,2],B,[7,1,2]),
 '7':([0,2,1,11,1],[0,2,1,11,1]+A+[4]+[10,1,3,2],A,[10,1,3,2]),
 '-841':([0,1,2,2,1,7,1],[0,1,2,2,1,7,1]+[13]+B+[12,1,2,2,1,2],B,[12,1,2,2,1,2])}
for k,(H,w0,V,T) in fams.items():
    G1=mul(mul(Mw(H),Mw(V)),inv(Mw(H)))
    R=Mw(w0); D=det(R); gb=(R[0],R[1]*D,R[2],R[3]*D)
    Y,n=gb[0],gb[2]; X=EnY(n,Y)
    N=Nmat(X,gb); print(k,'N=',N,'det',det(N),'N e0=',(N[0],N[2]))
    G2=ratconj(N,inv(G1)); print('  N^-1 G1^-1 N =',G2)
    MT=Mw(T); Dm=(1,0,0,D)
    G2w=mul(mul(inv(mul(MT,Dm)),Mw(V)),mul(MT,Dm)); print('  (M_T D)^-1 M_V (M_T D) =',G2w)
