# (a) un point realisable dans une classe l'est en CHAQUE couple admissible de la classe (conjugaison par Gamma_0(28)) :
#     test sur le point (34,44) du temoin, en des couples non-sols ;
# (b) points-sols de (1,27,27) realisables chez les jumelles : pompe G au couple jumeau X, valeurs de d2 le long de G^j X G^-j.
import re, ast
from mklib import *
def rows(f): return [tuple(map(int,l.split())) for l in open('../S2/small_%s.txt'%f)]
W=rows('1-1-1-2-1-2-1-2-6_1000000000'); T=rows('1-9-11-2-2_100000000000')
def d2X(X):
    nY=pairX(X); return d2nY(*nY)
print('(a) temoin, point (34,44), couples non-sols :')
for n,Y,dd in W[1:8]:
    X=EnY(n,Y); G=realise(X,34,44,pump=True)
    print('   (n,Y)=(%d,%d) d2=%d  pompe G=%s'%(n,Y,dd,G[0] if G else None))
print('(a2) jumelles, point (34,-44), premiers couples :',[bool(realise(EnY(n,Y),34,-44,pump=True)) for n,Y,dd in T[:8]])
print('(b) points-sols de (1,27,27) realisables chez les jumelles :')
cnt=0
for line in open('soilpoints_ins_12727.txt'):
    y,z=map(int,line.split()[:2])
    for n,Y,dd in T[:3]:
        X=EnY(n,Y); G=realise(X,y,z,pump=True)
        if not G: break
        G=G[0]; Gi=inv(G); vals=[]; Xp=X
        for j in range(4): vals.append(d2X(Xp)); Xp=mul(mul(G,Xp),Gi)
        vals2=[]; Xp=X
        for j in range(4): vals2.append(d2X(Xp)); Xp=mul(mul(Gi,Xp),G)
        print('   (y,z)=(%d,%d) jumeau (n,Y)=(%d,%d) : d2(G^j X G^-j), j=0..3 :'%(y,z,n,Y),vals,' j=0..-3 :',vals2)
    cnt+=1
    if cnt>=6: break
