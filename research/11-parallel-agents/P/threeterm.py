"""Lemme 3 termes (K) : verif exacte. Pour g quelconque : Phi1(STg)=Phi1(Sg)+Phi1(g)+a/2+c."""
from plib import *
import sys
N=int(sys.argv[1]) if len(sys.argv)>1 else 40
bad=0;n=0
for c in range(-N,N+1):
  for a in range(-N,N+1):
    if gcd(a,c)!=1: continue
    g=mk(a,c)
    for k in (0,1,-3):
      g2=mul(g,(1,k,0,1)); a_,b_,c_,d_=g2
      lhs=Phi1(mul(Sm,mul(Tm,g2))); rhs=Phi1(mul(Sm,g2))+Phi1(g2)+Fr(a_,2)+c_
      n+=1
      if lhs!=rhs: bad+=1
print('(K) teste',n,'matrices, echecs',bad)
# forme symetrique positive : p,q>0
bad=0;m=0
for p in range(1,N):
  for q in range(1,N):
    if gcd(p,q)!=1: continue
    nn=p+q; X=nn*nn*S22(p,nn)-p*p*S22(q,p)-q*q*S22(p,q)
    R=Fr(1,30)*(Fr(p,2)+q-(Fr(q*q,2*nn)-Fr(q*q,2*p)-Fr(p*p,2*q)-Fr(1,2*p*q*nn)))

    m+=1
    if X!=R: bad+=1
print('3 termes p,q>0 :',m,'echecs',bad)
