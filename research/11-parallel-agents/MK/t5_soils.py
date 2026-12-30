# Tache 2 : sols (d2=0) des classes fertiles m=28, pompes neutres par insertion de blocs (methode PU),
# invariants (x,y,z,kappa,g,h=|g|/196, classe de X) ; puis realisabilite dans la classe des jumelles et du miroir.
import sys, random, collections, itertools
from mklib import *
sys.path.insert(0,'../PU'); from pumpcore import seq, G2of, rofg
random.seed(5)
rot=lambda w:[tuple(w[i:]+w[:i]) for i in range(len(w))]
CL={'temoin':('1-1-1-2-1-2-1-2-6_1000000000',[[7,1,2,1],[1,1,10,1]]),
    'cousin':('2-2-5-5-5_1000000000',[[13,4,1],[4,1,1],[1,1,10,1],[7,1,2,1],[2,5],[5,5],[2,2]]),
    '14835':('1-4-8-3-5_1000000000',[[3,1,1,8],[3,8,1,1],[1,1,10,1],[7,1,2,1]]),
    '12727':('1-27-27_1000000000',[[1,1,10,1],[7,1,2,1],[27,27],[1,27]])}
NS=int(sys.argv[1]) if len(sys.argv)>1 else 40
Xt=EnY(*[tuple(map(int,l.split())) for l in open('../S2/small_1-9-11-2-2_100000000000.txt')][0][:2])
Xm=EnY(*[tuple(map(int,l.split())) for l in open('../S2/small_1-2-2-11-9_100000000000.txt')][0][:2])
out=open('soilpoints.txt','w')
summ=collections.Counter()
for name,(f,blocks) in CL.items():
    L=[tuple(map(int,l.split())) for l in open('../S2/small_%s.txt'%f)]
    soils=[(n,Y) for n,Y,dd in L if dd==0][:NS]
    Vs=[]
    for b in blocks:
        for v in rot(b):
            if v not in Vs: Vs.append(v)
    npts=0; seen=set()
    for (n,Y) in soils:
        u=cf(Y,n); R=Mw(u); D=det(R); gw=(R[0],R[1]*D,R[2],R[3]*D); r=rofg(gw); s=Fr(r,m)
        U=(m*r,0,0,m) if False else (m,m*s,0,m)
        U=(m,int(m*s),0,m); X=tuple(int(v) for v in (1+U[0]*inv(gw)[0]+U[1]*inv(gw)[2], U[0]*inv(gw)[1]+U[1]*inv(gw)[3], U[3]*inv(gw)[2], 1+U[3]*inv(gw)[3]))
        assert det(X)==-1 and tr(X)==x0
        cX=cls(ideal_of_X(X))
        for i in range(1,len(u)+1):
            for V in Vs:
                MV=Mw(V)
                if det(MV)==-1: MV=mul(MV,MV)
                G1=mul(mul(Mw(u[:i]),MV),inv(Mw(u[:i])))
                if G2of(G1,s) is None: continue
                vals,G2,ng=seq(gw,G1,4)
                if ng or len(set(vals))!=1: continue
                y,z=tr(G1),tr(mul(X,G1)); g=gram(x0,y,z); k=kappa(x0,y,z)
                key=(name,n,Y,y,z)
                if key in seen: continue
                seen.add(key); npts+=1
                assert g%196==0, (name,n,Y,G1,g)
                h=abs(g)//196
                rt=realise(Xt,y,z); rtp=realise(Xt,y,z,pump=True)
                rm=realise(Xm,y,z); rmp=realise(Xm,y,z,pump=True)
                own=realise(X,y,z,pump=True)
                fh=str(pari.factor(h)).replace(' ','')
                print(name,cX,n,Y,'G=',G1,'y=',y,'z=',z,'kappa=',k,'g=',g,'h=',fh,'| jumelles:',len(rt),len(rtp),'miroir:',len(rm),len(rmp),'soi(pompe):',len(own),file=out,flush=True)
                summ[(name,'pts')]+=1; summ[(name,'jum_libre')]+=bool(rt); summ[(name,'jum_pompe')]+=bool(rtp)
                summ[(name,'mir_libre')]+=bool(rm); summ[(name,'mir_pompe')]+=bool(rmp); summ[(name,'soi')]+=bool(own)
    print(name,'sols',len(soils),'points (sol,pompe neutre)',npts,flush=True)
for k,v in sorted(summ.items()): print(k,v)
