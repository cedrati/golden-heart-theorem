# Controles : (1) relation TL_3 = Prop.1 ; (2) JJbar = N6*Sig*Sigbar - delta^2 (Lawrence-Rosenstein Cor 7.5) ;
# (3) congruence D et sommes de Dedekind
import random
from fractions import Fraction as F
from sympy import symbols, Matrix, simplify, expand, eye
from math import gcd
u=symbols('u'); d=u-1/u; N6=d**2+1
T=Matrix([[u,1],[0,1/u]]); S=Matrix([[0,-1],[1,0]]); E=(T-eye(2)/u).applyfunc(expand)
ex=lambda M:M.applyfunc(expand)
bar=lambda f:expand(f.subs(u,1/u))
l=Matrix([[d,1]]); e1=Matrix([1,0]); w=Matrix([1,-d])
random.seed(1); ok=[0]*6; n=0
for _ in range(40):
    g=eye(2)
    for _ in range(random.randint(1,5)): g=ex(g*T**random.choice([-3,-2,-1,1,2,3])*S)
    gi=ex(g.adjugate()); n+=1
    J=expand((g*w)[1]); Sg=g[1,0]; Jb=bar(J)
    c=expand((l*g*e1)[0]); ci=expand((l*gi*e1)[0])
    ok[0]+= ex(E*g*E-c*E)==Matrix.zeros(2)          # E g E = c(g) E
    ok[1]+= expand(c-Jb)==0 and expand(ci+J)==0      # c(g)=Jbar, c(g^-1)=-J
    ok[2]+= expand((T*g*T*gi).trace()-2+J*Jb)==0
    ok[3]+= expand(J*Jb+d**2-N6*Sg*bar(Sg))==0
    ok[4]+= ex(E*g*E*gi*E+J*Jb*E)==Matrix.zeros(2)   # EFE = -JJbar E
print("sur",n,ok)
def s(h,k):
    f=lambda x:0 if x.denominator==1 else x-(x.numerator//x.denominator)-F(1,2)
    return sum(f(F(i,k))*f(F(h*i,k)) for i in range(1,k))
bad=0;m=0
for k in range(2,60):
    for a in range(1,k):
        if gcd(a,k)==1:
            m+=1; v=12*k*s(a,k); bad+= v.denominator!=1 or (int(v)-a-pow(a,-1,k))%k!=0
print("12 k s(a,k) = a+a* mod k :",m,"cas, echecs",bad)
