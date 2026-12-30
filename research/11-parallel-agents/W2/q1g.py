import sys,math; sys.path.insert(0,'.')
from w2lib import *
sys.path.insert(0,'../PU'); from pumpcore import G2of
from fractions import Fraction as Fr
cases=[((85,24),(38733, -10943, 136976, -38699)),((811,438),(121, -47, 224, -87)),((115051,44672),(-87, 47, -224, 121))]
for (n,Y),G in cases:
    g=gamb(n,Y); r=rofg(g); s=Fr(r,28); G2=G2of(G,s)
    U=(28,r,0,28); ga=(g[0]+28,g[1]+r,n,g[3]+28)
    print((n,Y),'gamma',g,'r',r,'G',G,'G2',G2)
    print('   gamma^-1 G gamma =',mul(mul(inv(g),G),g))
    print('   G2 gamma^-1... gamma G2 gamma^-1 =',mul(mul(g,G2),inv(g)))
    print('   (g+U)^-1 G (g+U) =',mul(mul(inv(ga),G),ga) if det(ga)in(1,-1) else 'det',det(ga))
    X=EnY(n,Y); print('   X',X,' G X G^-1 X^-1 tr',(lambda C:C[0]+C[3])(mul(mul(G,X),mul(inv(G),inv(X)))))
