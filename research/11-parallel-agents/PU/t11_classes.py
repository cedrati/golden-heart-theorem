# Toutes les classes : insertions de blocs G1 = M_H M_V M_H^-1 (V^2 si det -1), pompe bilaterale ;
# neutralite j<=30 (exacte), classe preservee, derive alpha et critere un pas.
from pumpcore import *
import random, collections
random.seed(8)
rot=lambda w:[w[i:]+w[:i] for i in range(len(w))]
cls={'1-9-11-2-2_100000000000':[[1,1,10,1]],'2-2-5-5-5_1000000000':[[13,4,1],[4,1,1]],
     '1-4-8-3-5_1000000000':[[3,1,1,8],[3,8,1,1]],'1-1-1-2-1-2-1-2-6_1000000000':[[7,1,2,1]],'1-27-27_1000000000':[[1,1,10,1],[7,1,2,1]]}
for f,blocks in cls.items():
    L=[tuple(map(int,l.split())) for l in open('../S2/small_%s.txt'%f)]
    KEY=key_nY(m,L[0][0],L[0][1])
    Vs=[]
    for b in blocks:
        for v in rot(b):
            if v not in Vs: Vs.append(v)
    st=collections.Counter(); J=31; longchk=0
    for (n,Y,dd) in random.sample(L,min(150,len(L))):
        u=cf(Y,n); R=Mw(u); D=det(R); gw=(R[0],R[1]*D,R[2],R[3]*D); s=Fr(rofg(gw),m)
        for i in range(1,len(u)+1):
            for V in Vs:
                MV=Mw(V); 
                if det(MV)==-1: MV=mul(MV,MV)
                G1=mul(mul(Mw(u[:i]),MV),inv(Mw(u[:i])))
                if G2of(G1,s) is None: continue
                jj=J if longchk<20 else 4
                vals,G2,ng=seq(gw,G1,jj)
                if ng: st['n<=0']+=1; continue
                neutral=len(set(vals))==1
                if jj==J and neutral: longchk+=1
                g1=mul(mul(G1,gw),G2); keyok=key_nY(m,g1[2],g1[0]%g1[2])==KEY
                alpha0= trg2(G1)==trg2(G2)
                st[('neutre' if neutral else 'non neutre', 'un-pas' if vals[1]==vals[0] else '-', 'cle ok' if keyok else 'CLE?', 'tr g2 egal' if alpha0 else 'tr g2 diff')]+=1
    print(f, 'blocs',blocks, 'familles verifiees j<=30:',longchk)
    for k,v in sorted(st.items(),key=str): print('   ',k,v)
