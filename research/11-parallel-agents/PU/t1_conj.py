# Theoreme 1 : familles de LV = orbites de conjugaison X -> G1 X G1^-1, G1 = M_H M_V M_H^-1 in Gamma0(28)
from pulib import *
A=[1,1,10,1]; B=[10,1,1,1]
fams={'34':([0,1,2,2,1,1,1],lambda j:[0,1,2,2,1,1,1]+B*j+[10,1,4]+B*j+[7,1,2],B),
 '7':([0,2,1,11,1],lambda j:[0,2,1,11,1]+A*(j+1)+[4]+B*j+[10,1,3,2],A),
 '-841':([0,1,2,2,1,7,1],lambda j:[0,1,2,2,1,7,1]+B*j+[13]+B*(j+1)+[12,1,2,2,1,2],B)}
J=31
for k,(H,f,V) in fams.items():
    G=mul(mul(Mw(H),Mw(V)),inv(Mw(H)))
    Y0,n0=fromcf(f(0)); X0=EnY(n0,Y0); key0=key_nY(m,n0,Y0); lev0=d2(n0,Y0)
    X=X0; ok=0
    for j in range(J):
        Y,n=fromcf(f(j)); Xj=EnY(n,Y)
        assert Xj==X, (k,j)
        assert key_nY(m,n,Y)==key0 and d2(n,Y)==lev0
        ok+=1; X=conj(G,X)
    print('famille',k,'G1=',G,'tr',G[0]+G[3],'G1 in Gamma0(28):',inG0(G),'j=0..%d OK'%(J-1),'d2/240=',lev0//240,'n_30 ~ 10^%d'%len(str(n)))
