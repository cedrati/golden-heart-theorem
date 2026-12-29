"""Verifie exactement, sur tous les c admissibles d'une boite : (a) n,Y = ceux de l'agent T (AB de K) ;
(b) R = mY^2 - tY + m = 0 mod n ; (c) q_E dans la base orientee (F',h) vaut phi(n,Y) = [-mn, 2mY-t, -R/n] ;
(d) pgcd(n,m)=1 ; (e) cle (contenu, classe) de phiT(n,Y)=[n,2mY-t,mR/n] constante ; (f) classe de phi = classe de q_E."""
import sys
from cplib import *
from tlib import setup
from step1_identity import AB
def run(w,Nmax,emul=3,verbose=True):
    E,A,m,t=data(w)
    _,_,_,h=setup(w)
    q=qE(E); kq=key(q)
    keysT={}; keysphi={}; cnt=0; bad=[]; gcds={}
    for N in range(0,Nmax+1):
        for e in range(-emul*max(N,1),emul*max(N,1)+1):
            if N==0 and e<=0: continue
            f=(e,N); F=admissible(A,m,f)
            if F is None: continue
            n,Y=nY(A,m,f,F); cnt+=1
            if n==0: bad.append(('n=0',f)); continue
            gcds[gcd(n,m)]=gcds.get(gcd(n,m),0)+1
            # (a) comparaison avec T/K
            r=AB(E,m,h,e,N)
            assert r is not None
            cp,Am,Bm=r; sig=(Am[0]-Bm[0])//m; nT=abs(Am[2]); YT=(sig*Bm[0])%nT
            if nT!=abs(n) or YT!=Y%abs(n): bad.append(('T',f,n,Y,nT,YT))
            # (c) forme dans la base (F',h)
            hh=((f[0]-Y*F[0])//n,(f[1]-Y*F[1])//n); assert det(F,hh)==1
            P=(F[0],hh[0],F[1],hh[1])
            # q o P
            def qv(v): return det(v,mv(E,v))
            a_=qv(F); c_=qv(hh); b_=qv((F[0]+hh[0],F[1]+hh[1]))-a_-c_
            if (a_,b_,c_)!=phi(m,t,n,Y): bad.append(('phi',f))
            kp=key(phi(m,t,n,Y)); keysphi[kp]=keysphi.get(kp,0)+1
            nn=abs(n); kT=key(phiT(m,t,nn,Y)); keysT[kT]=keysT.get(kT,0)+1
    ok = not bad and list(keysphi)==[kq] and len(keysT)==1 and set(gcds)=={1}
    if verbose:
        print(w,'m=%d'%m,'admissibles:',cnt,'gcd(n,m):',gcds,'cles phiT:',keysT,'cle phi==cle qE:',list(keysphi)==[kq],'echecs:',bad[:3],'OK' if ok else 'PROBLEME',flush=True)
    return ok,cnt,keysT,gcds,bad
if __name__=='__main__':
    for s in sys.argv[2:]:
        run(tuple(int(x) for x in s.split(',')),int(sys.argv[1]))
