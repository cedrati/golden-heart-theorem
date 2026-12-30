# Preuve (tout j) de la neutralite pour les 3 familles des jumelles :
# (a) pompe bilaterale : G1 U G2 = U, mot_j = G1^j gamma0 G2^j  (aussi en Lean pour la famille 34)
# (b) Thm C : d2(j) = beta + alpha j + p lam^2j + p' lam^-2j  => d2(0..3) egaux suffit ; ici j=0..30 exact
# (c) alpha = 2 m c(G1)(tr g2(G2)-tr g2(G1))/(tr^2-4) = 0
from pumpcore import *
A=[1,1,10,1]; B=[10,1,1,1]
fams={'34':([0,1,2,2,1,1,1],B,[10,1,4],B,[7,1,2],0),
      '7':([0,2,1,11,1],A,A+[4],B,[10,1,3,2],0),
      '-841':([0,1,2,2,1,7,1],B,[13]+B,B,[12,1,2,2,1,2],0)}
for k,(H,V,C,W,T,_) in fams.items():
    word=lambda j:H+V*j+C+W*j+T
    R=Mw(word(0)); D=det(R); g0=(R[0],R[1]*D,R[2],R[3]*D); r=rofg(g0); U=(m,r,0,m)
    G1=mul(mul(Mw(H),Mw(V)),inv(Mw(H)))
    MTD=mul(Mw(T),(1,0,0,D)); G2=mul(mul(inv(MTD),Mw(W)),MTD)
    assert mul(mul(G1,U),G2)==U
    vals=[]; KEY=key_nY(m,g0[2],g0[0])
    for j in range(31):
        Rj=Mw(word(j)); Dj=det(Rj); gj=(Rj[0],Rj[1]*Dj,Rj[2],Rj[3]*Dj)
        Y,n=gj[0],gj[2]; assert Dj==D and rofg(gj)==r and EnY(n,Y) is not None and key_nY(m,n,Y)==KEY
        assert d2g(gj)==d2(n,Y); vals.append(d2(n,Y))
    alpha=Fr(2*m*G1[2]*(trg2(G2)-trg2(G1)),(G1[0]+G1[3])**2-4)
    print('famille',k,': G1',G1,'G2',G2,'U',U,'| tr g2(G1)=',trg2(G1),'tr g2(G2)=',trg2(G2),'alpha=',alpha,
          '| d2/240 constant j<=30:',set(v//240 for v in vals))
