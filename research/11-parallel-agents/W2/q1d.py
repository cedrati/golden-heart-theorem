# Q1d : le coeur (85,24) du temoin, ses pompes neutres de trace 34 (insertions), familles j=0..4 ; idem 811.
import sys,math,itertools
sys.path.insert(0,'.')
from w2lib import *
sys.path.insert(0,'../PU'); from pumpcore import G2of, seq, analyse
from fractions import Fraction as Fr
Vs=set()
for ell in (2,4,6):
    for v in itertools.product(range(1,13),repeat=ell):
        M=Mw(v)
        if M[0]+M[3]==34: Vs.add(v)
for (n,Y) in [(85,24),(811,438),(99371,20974),(115051,44672)]:
    u=cf(Y,n); g=gamb(n,Y); r=rofg(g); X=EnY(n,Y)
    print('== coeur',(n,Y),'cf(Y/n)=',u,'cf((Y+28)/n)=',cf((Y+28)%n,n),'gamma=',g,'r=',r,'r mod 28=',r%28,'n mod 28=',n%28)
    seen=set()
    for i in range(len(u)+1):
        for V in sorted(Vs):
            G1=mul(mul(Mw(u[:i]),Mw(V)),inv(Mw(u[:i])))
            G2=G2of(G1,Fr(r,m))
            if G2 is None: continue
            vals,_,neg=seq(g,G1,6)
            if neg: continue
            if len(set(vals))==1 and G1 not in seen:
                seen.add(G1)
                ns=[]; gj=g
                for j in range(4): ns.append(gj[2]); gj=mul(mul(G1,gj),G2)
                print('  pompe neutre: i=%d V=%s G1=%s G2=%s n_j=%s  niveau=%s'%(i,V,G1,G2,ns,vals[0]/240))
            elif vals[1]==vals[0]==0: pass
    if not seen: print('  aucune pompe neutre de trace 34 par insertion')
