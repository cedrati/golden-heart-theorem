"""Piste P : verifications exactes de toutes les etapes de la preuve (voir REPORT.md)."""
import os, sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..','C'))
import lib as C
from plib import *
import sympy as sp
ok=lambda b,msg: print(('OK  ' if b else 'ECHEC ')+msg)
# --- E1 : rho est un morphisme de SL2(Z) : rho(S)^2=-1, rho(ST)^3=-1 ; et C.rho(g) (Euclide) = produit des lettres
u=sp.symbols('u'); Sx=sp.Matrix([[0,-1],[1,0]]); Tx=sp.Matrix([[u,1],[0,1/u]])
ok(sp.simplify(Sx**2+sp.eye(2))==sp.zeros(2) and sp.simplify((Sx*Tx)**3+sp.eye(2))==sp.zeros(2),'E1 relations S^4=1, (ST)^3=S^2')
def mom(P):  # moments of a Laurent poly : P(1), sum k p_k, sum k^2 p_k
    cs=P.coeffs(); return [sum(Fr(c)*(i+P.s)**r for i,c in enumerate(cs)) for r in (0,1,2)]
def word_rho(g):
    w,s=word(g); R=[[C.ONE,C.ZERO],[C.ZERO,C.ONE]]
    Tl=[[C.U,C.ONE],[C.ZERO,C.UI]]; Til=[[C.UI,-C.ONE],[C.ZERO,C.U]]
    for L in w: R=C.mm(R,{'S':C.S,'T':Tl,'t':Til}[L])
    return R if s==1 else [[-x for x in r] for r in R]
# --- E2/E3 : developpements Sigma = c+(d-a)x+(F1-b-c)x^2, J = c-(a+d)x+(b+c+F1)x^2 ; E4 : kappa2 formulas
bad=[0,0,0,0];n=0
for c in range(1,41):
  for a in range(-45,46):
    if gcd(a,c)!=1: continue
    for k in (0,2,-1):
      g=mul(mk(a,c),(1,k,0,1)); a_,b_,c_,d_=g; n+=1
      R=C.rho(g); R2=word_rho(g)
      if any(not (R[i][j]-R2[i][j]).iszero() for i in (0,1) for j in (0,1)): bad[0]+=1
      Sg=R[1][0]; Jg=R[1][0]-C.DEL*R[1][1]
      s0,s1,s2=mom(Sg); j0,j1,j2=mom(Jg); F1=F(g)[1]
      if (s0,s1,s2/2)!=(c_,d_-a_,F1-b_-c_): bad[1]+=1
      if (j0,j1,j2/2)!=(c_,-(a_+d_),b_+c_+F1): bad[2]+=1
      kS=s2/s0-(s1/s0)**2; kJ=j2/j0-(j1/j0)**2   # kappa2 = (log P(e^x))'' at 0
      if kS!=60*c*S22(a_,c)-Fr(11,3)+Fr(2,c*c) or kJ!=60*c*S22(a_,c)+Fr(1,3)-Fr(2,c*c): bad[3]+=1
ok(bad[0]==0,'E2a rho(Euclide)=rho(mot) sur %d matrices'%n)
ok(bad[1]==0,'E2 developpement de Sigma (%d)'%n); ok(bad[2]==0,'E3 developpement de J (%d)'%n)
ok(bad[3]==0,'E4 formules kappa2 de K (%d)'%n)
# --- E5 : algebre kappa2 a partir de F1 (symbolique)
a,b,c,d,S=sp.symbols('a b c d S22'); F1=30*c**2*S-sp.Rational(5,6)*c+(a**2+d**2)/(2*c)
sub={b:(a*d-1)/c}
kS=sp.simplify(((2*c*(F1-b-c)-(d-a)**2)/c**2).subs(sub)); kJ=sp.simplify(((2*c*(b+c+F1)-(a+d)**2)/c**2).subs(sub))
ok(sp.simplify(kS-(60*c*S-sp.Rational(11,3)+2/c**2))==0 and sp.simplify(kJ-(60*c*S+sp.Rational(1,3)-2/c**2))==0,'E5 kappa2 en fonction de F1')
# --- E6 : partie quadratique de (K) et identite rationnelle
Q=(c**2+(b+d)**2)/(2*(a+c))-(c**2+b**2)/(2*a)-(a**2+d**2)/(2*c)
ok(sp.simplify((Q-(c**2/(2*(a+c))-c**2/(2*a)-a**2/(2*c)-1/(2*a*c*(a+c)))).subs(sub))==0,'E6 Q ne depend que de a,c')
Rr=((a**2+a*c+c**2)**2+1)/(60*a*c*(a+c))
ok(sp.simplify(30*Rr-(a/2+c-(c**2/(2*(a+c))-c**2/(2*a)-a**2/(2*c)-1/(2*a*c*(a+c)))))==0,'E6b 30R = a/2+c-Q')
# --- E7 : identite ponctuelle de fractions rationnelles et bilan des droites (preuve de Fourier)
p,q,m,k=sp.symbols('p q m k'); nn=p+q
A_,C_,E_,B_=m,k,k-m,nn*k-p*m
lhs=nn**3/(A_**2*B_**2)-p**3/(C_**2*B_**2)-q**3/(E_**2*B_**2); rhs=q/(A_**2*C_**2)+p/(A_**2*E_**2)-nn/(C_**2*E_**2)
ok(sp.simplify(lhs-rhs)==0,'E7 identite ponctuelle n^3/(A^2B^2)-p^3/(C^2B^2)-q^3/(E^2B^2)=q/(A^2C^2)+p/(A^2E^2)-n/(C^2E^2)')
fourX=sp.Rational(1,45)*(nn**3/p**2+nn**3/q**2-p**3/nn**2-p**3/q**2-q**3/nn**2-q**3/p**2-q/(nn**2*p**2)-p/(nn**2*q**2)+nn/(p**2*q**2))
ok(sp.simplify(fourX-4*Rr.subs({a:p,c:q}))==0,'E7b bilan des droites = 4R')
# --- E8 : cas degeneres de (K) et de la periodicite (c=0, a=0, a+c=0), symboliquement en le parametre
def Phi1s(g):
    a_,b_,c_,d_=g
    if c_==0: return b_
    s22=sp.Rational(1,36) if abs(c_)==1 else None
    return 30*c_*abs(c_)*s22-sp.Rational(5,6)*c_+(a_**2+d_**2)/(2*c_)
t=sp.symbols('t',integer=True)
def M(*e): return sp.Matrix(2,2,list(e))
def tup(Mx): return (Mx[0,0],Mx[0,1],Mx[1,0],Mx[1,1])
Sm_=M(0,-1,1,0); Tm_=M(1,1,0,1)
fam=[M(1,t,0,1),M(-1,-t,0,-1),M(0,-1,1,t),M(0,1,-1,-t),M(1,1-t,-1,t),M(-1,t-1,1,-t)]
good=True
for g in fam:
    a_,b_,c_,d_=tup(g)
    e1=sp.simplify(Phi1s(tup(Sm_*Tm_*g))-Phi1s(tup(Sm_*g))-Phi1s(tup(g))-a_/sp.Integer(2)-c_)
    e2=sp.simplify(Phi1s(tup(Tm_*g))-Phi1s(tup(g))-a_-c_/sp.Integer(2))
    good&= (e1==0 and e2==0)
ok(good,'E8 cas degeneres (c=0, a=0, a+c=0) de (K) et de la periodicite')
# --- E9 : base Phi(I)=0, imparite
ok(Phi1((1,0,0,1))==0 and Phi1(mul(Sm,(1,0,0,1)))==0,'E9 base Phi(I)=(0,0)')
