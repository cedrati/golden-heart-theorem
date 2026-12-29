"""Certification d'un zero de d2 (n,Y) : trouve c=e/N avec |det((E-I)f,f)| = m n (qfbsolve PARI, toutes les
solutions modulo automorphismes), garde celles dont (n,Y) (agent T : n=|A21|, Y=sig*B11 mod n) coincide,
puis teste D_c == 0 exactement (C/lib.py) et Sigma(B) = u^k J(A) (K/step1).  usage: cert.py mot n Y"""
import os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
for d in ('C','K','T'): sys.path.insert(0, os.path.join(HERE,'..',d))
from math import gcd
import cypari2
pari=cypari2.Pari()
from klib import *
from step1_identity import setup, AB
import lib as Clib
def certify(w,n,Y,verbose=True):
    E,m,M,h=setup(w)
    qa,qb,qc=-E[2],E[0]-E[3],E[1]          # Q(e,N)=qa e^2+qb eN+qc N^2 = det(E f,f)
    g=gcd(gcd(abs(qa),abs(qb)),abs(qc))
    res=[]
    for sgn in (1,-1):
        tgt=sgn*m*n
        if tgt%g: continue
        sols=pari.qfbsolve(pari.Qfb(qa//g,qb//g,qc//g), tgt//g, 1)
        for s in sols:
            e,N=int(s[0]),int(s[1])
            for (e,N) in ((e,N),(-e,-N)):
                if N<0 or (N==0 and e<=0) or gcd(e,N)!=1: continue
                r=AB(E,m,h,e,N)
                if r is None: continue
                cp,A,B=r; nn=abs(A[2]); sig=(A[0]-B[0])//m
                if nn!=n or (sig*B[0])%n!=Y%n: continue
                D,_=Clib.Dc(E,m,M,e,N)
                R=Sig(B)-U*Jw(A); ok=(R.p==0)   # Sigma(B) = u J(A) exactement
                res.append((e,N,D.iszero() and ok))
                if verbose: print('c = %d/%d : n=%d Y=%d  D_c==0 : %s ; Sigma(B)==u*J(A) : %s'%(e,N,nn,(sig*B[0])%n,D.iszero(),ok),flush=True)
    return res
if __name__=='__main__':
    w=tuple(int(a) for a in sys.argv[1].split(',')); n=int(sys.argv[2]); Y=int(sys.argv[3])
    r=certify(w,n,Y); print('solutions trouvees',len(r),'certifiees (D_c=0)',sum(1 for x in r if x[2]))
