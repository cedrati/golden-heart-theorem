# points-sols du temoin realisables (pompe) chez les jumelles : la pompe correspondante au jumeau est-elle neutre ?
from mklib import *
T=[tuple(map(int,l.split())) for l in open('../S2/small_1-9-11-2-2_100000000000.txt')]
def d2X(X): return d2nY(*pairX(X))
for line in open('soilpoints_ins_temoin.txt'):
    if '(8, 1)' not in line.split('classes(pompe)')[1].split('nb')[0]: continue
    y,z=map(int,line.split()[:2])
    for n,Y,dd in T[:3]:
        X=EnY(n,Y); G=realise(X,y,z,pump=True)[0]; Gi=inv(G); v=[]; Xp=X
        for j in range(3): v.append(d2X(Xp)); Xp=mul(mul(G,Xp),Gi)
        print('(y,z)=(%d,%d) jumeau (%d,%d) d2 le long de la pompe j=0,1,2 :'%(y,z,n,Y),v)
