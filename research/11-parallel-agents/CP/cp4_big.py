"""Tests a grand n.  A : c admissibles aleatoires (coordonnees ~1e6..1e9, n jusqu'a ~1e19) des jumelles, du miroir et
de 2 classes fertiles : Y = Y de T (AB de K), pgcd(n,m)=1, q_E o [F'|h] = phi(n,Y), identite phiT(n,Y)(x,-y) = -q_E(xF'+myh)/m,
F' mod m sur la droite fixe, cle de phiT(|n|,Y) = classe T.  B : couples (n,Y) produits par S2 (samp_*, small_*) :
cle de phi(-n,Y) = cle de q_E (donc chacun provient d'un c admissible, reciproque demontree)."""
import random, sys
from cplib import *
from tlib import setup
from step1_identity import AB
random.seed(11)
def line_key(F,m):
    # representant canonique de la droite engendree par F mod m (F primitif)
    return min(((u*F[0])%m,(u*F[1])%m) for u in range(1,m) if gcd(u,m)==1)
def partA(w,Ttarget,trials,scale):
    E,A,m,t=data(w); _,_,_,h=setup(w)
    res=[(e,N) for e in range(m) for N in range(m) if mv(A,(e,N))[0]%m==0 and mv(A,(e,N))[1]%m==0]
    cnt=0; bad=0; lines=set(); maxn=0
    while cnt<trials:
        r=random.choice(res); f=(r[0]+m*random.randint(-scale,scale), r[1]+m*random.randint(0,scale))
        if f[1]==0: continue
        F=admissible(A,m,f)
        if F is None: continue
        n,Y=nY(A,m,f,F); cnt+=1; maxn=max(maxn,abs(n))
        ok=gcd(n,m)==1
        rr=AB(E,m,h,f[0],f[1]); cp,Am,Bm=rr; sig=(Am[0]-Bm[0])//m; nT=abs(Am[2])
        ok&= nT==abs(n) and (sig*Bm[0])%nT==Y
        hh=((f[0]-Y*F[0])//n,(f[1]-Y*F[1])//n)
        qv=lambda v: det(v,mv(E,v))
        ph=phi(m,t,n,Y); pT=phiT(m,t,n,Y)
        ok&= (qv(F),qv((F[0]+hh[0],F[1]+hh[1]))-qv(F)-qv(hh),qv(hh))==ph
        for (x,y) in [(1,0),(0,1),(1,1),(2,-3)]:
            ok&= m*(pT[0]*x*x-pT[1]*x*y+pT[2]*y*y) == -qv((x*F[0]+m*y*hh[0],x*F[1]+m*y*hh[1]))
        lines.add(line_key(F,m))
        ok&= key(phiT(m,t,abs(n),Y))==Ttarget
        bad+= not ok
    print(w,'A: c testes',cnt,'max|n| %.2e'%maxn,'echecs',bad,'droites de F mod m :',len(lines),flush=True)
def partB(w,files):
    E,A,m,t=data(w); kq=key(qE(E)); cnt=0; bad=0
    for fn in files:
        for l in open(fn):
            n,Y=int(l.split()[0]),int(l.split()[1])
            cnt+=1; bad+= not (gcd(n,m)==1 and (m*Y*Y-t*Y+m)%n==0 and key(phi(m,t,-n,Y))==kq)
    print(w,'B: couples S2 testes',cnt,'echecs',bad,flush=True)
S='../S2/'
for w,T,tag in [((1,9,11,2,2),(1,(-560,590,119)),'1-9-11-2-2'),((1,2,2,11,9),(1,(-560,530,149)),'1-2-2-11-9'),
                ((2,2,5,5,5),(1,(-313,472,313)),'2-2-5-5-5'),((1,1,1,2,1,2,1,2,6),(1,(-109,760,85)),'1-1-1-2-1-2-1-2-6')]:
    for sc in (10**4,10**7,10**9): partA(w,T,700,sc)
    big='100000000000' if tag in ('1-9-11-2-2','1-2-2-11-9') else '1000000000'
    partB(w,[S+'samp_%s_%s.txt'%(tag,big),S+'small_%s_%s.txt'%(tag,big)])
