# Bil(c,c0) := (d2(P_{c0} c) - d2(c) - t^2 d2(c0)) / (2t), t = det(f,f0). Symetrie ? rang de la matrice de Gram ?
import sys,math,pickle,random
from fastd2 import D2
sys.path.insert(0,'../C'); from lib import Eof
from fractions import Fraction as Fr
import sympy as sp
w,m=tuple(map(int,sys.argv[1].split())),int(sys.argv[2])
E=Eof(w); d2=D2(E,m)
G=pickle.load(open('gen_%s_1500.pkl'%'-'.join(map(str,w)),'rb'))
def Pc(c0,e,N,k=1):
    a,b=c0; P=(1+k*a*b,-k*a*a,k*b*b,1-k*a*b)
    x,y=P[0]*e+P[1]*N,P[2]*e+P[3]*N
    return (-x,-y) if y<0 else (x,y)
def Bil(c,c0):
    t=c[0]*c0[1]-c[1]*c0[0]
    if t==0: return Fr(d2(*c))
    return Fr(d2(*Pc(c0,*c))-d2(*c)-t*t*d2(*c0),2*t)
random.seed(11); pts=[(e,N) for v,e,N in random.sample(G['orb'],8)]
asym=0
for i in range(len(pts)):
    for j in range(i+1,len(pts)):
        x,y=Bil(pts[i],pts[j]),Bil(pts[j],pts[i])
        if x!=y: asym+=1
        if i==0 and j<4: print('Bil(ci,cj), Bil(cj,ci):',x,y)
print('paires non symetriques:',asym)
Gm=sp.Matrix(len(pts),len(pts),lambda i,j: Bil(pts[i],pts[j]))
print('rang Gram (8 points):',Gm.rank())
random.seed(12); pts=[(e,N) for v,e,N in random.sample(G['orb'],14)]
Gm=sp.Matrix(len(pts),len(pts),lambda i,j: Bil(pts[i],pts[j]))
print('rang Gram (14 points):',Gm.rank())
R=sp.Matrix(len(pts),len(pts),lambda i,j: Gm[i,j]/d2(*pts[j]))
print('rang de Bil(ci,cj)/d2(cj):',R.rank())
print('ligne 0 de Bil/d2(cj) :',[R[0,j] for j in range(6)])
print('colonne 0 :',[R[i,0] for i in range(6)])
# hypothese : Bil(c,c0)/d2(c0) = (x(c) - x(c0)) * ... ? on regarde R[i,j]-R[i,k]
print('(R_ij-1)/t_ij :')
for i in range(4):
    print([ (R[i,j]-1)/(pts[i][0]*pts[j][1]-pts[i][1]*pts[j][0]) if i!=j else None for j in range(5)])
print('d2 des points:',[d2(*p) for p in pts[:5]])
