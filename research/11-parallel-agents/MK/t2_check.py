# validation de realise() : (a) faits de W2 ; (b) direction necessaire sur paires aleatoires (X,G) ;
import random
from mklib import *
random.seed(2)
def rows(f): return [tuple(map(int,l.split())) for l in open('../S2/small_%s.txt'%f)]
WIT=rows('1-1-1-2-1-2-1-2-6_1000000000'); TWL=rows('1-9-11-2-2_100000000000'); MIR=rows('1-2-2-11-9_100000000000')
Xw=EnY(85,24); Xt=EnY(*TWL[0][:2]); Xm=EnY(*MIR[0][:2])
for nm,X in (('temoin',Xw),('jumelles',Xt),('miroir',Xm)):
    for z in (44,-44,-26700,-26612):
        r=realise(X,34,z,allsol=True); rp=realise(X,34,z,pump=True,allsol=True)
        print(nm,cls(ideal_of_X(X)),'(y,z)=(34,%d)'%z,'g=',gram(-784,34,z),' G trouves:',len(r),' dont pompes:',len(rp), r[:1])
# (b) necessaire : X conjugue aleatoire, G aleatoire de SL2
def rsl():
    while True:
        a,b,c=[random.randint(-30,30) for _ in range(3)]
        if a and (b*c+1)%a==0: return (a,b,c,(b*c+1)//a)
bad=0;N=0
for X in (Xw,Xt,Xm):
    for _ in range(150):
        P=rsl(); X2=mul(mul(P,X),inv(P)); G=rsl()
        y,z=tr(G),tr(mul(X2,G))
        if gram(-784,y,z)==0: continue
        N+=1
        r=realise(X,y,z)
        if not r: bad+=1; print('ECHEC',X,G)
print('direction necessaire :',N,'paires, echecs',bad)
