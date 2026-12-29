"""Tache 4 : pour les c des jumelles (pkl C, N<=1000), Delta_j = kappa_j(Sigma_B) - kappa_j(J_A), j=2..5,
avec les matrices exactes A, B de K (pas d'ambiguite de representant)."""
import pickle, sys, os
from phlib import *
sys.path.insert(0,os.path.join(HERE,'..','K'))
from klib import Sig, Jw
from step1_identity import setup, AB
word=tuple(int(x) for x in sys.argv[1].split(',')); src=sys.argv[2]; lim=int(sys.argv[3]) if len(sys.argv)>3 else 10**9
E,m,M,h=setup(word)
if src.endswith('.pkl'):
    k,r=pickle.load(open(src,'rb')); cs=[(e,N,d2) for d2,e,N,cp in r]
else:
    cs=[]
    for N in range(1,int(src)+1):
        for e in range(-3*N,3*N+1):
            if gcd(e,N)==1: cs.append((e,N,None))
cs.sort(key=lambda t:(abs(t[2]) if t[2] is not None else 0, t[1]))
out=[]
for e,N,d2 in cs[:lim]:
    rr=AB(E,m,h,e,N)
    if rr is None: continue
    cp,A,B=rr
    SB=Sig(B); JA=Jw(A)
    if SB.iszero() or JA.iszero(): continue
    kS=cumulants(SB,5); kJ=cumulants(JA,5)
    n=B[2]
    D=[kS[j]-kJ[j] for j in range(6)]
    d2c=Fr(n,2)*D[2]
    out.append(dict(e=e,N=N,n=n,a=A[0],b=B[0],d2pkl=d2,d2=d2c,D3=D[3],D4=D[4],D5=D[5],D1=D[1]))
pickle.dump(out,open('twins_%s_%s.pkl'%('-'.join(map(str,word)),os.path.basename(src)),'wb'))
print(len(out),'c ; d2 coherent avec pkl :',all(o['d2pkl'] is None or abs(o['d2'])==abs(o['d2pkl']) for o in out))
for o in out[:25]:
    n=o['n']
    print('%6d/%-5d n=%-9d d2=%-8s  n^3*D3=%-14s n^4*D4=%s'%(o['e'],o['N'],n,o['d2'],n**3*o['D3'],n**4*o['D4']))
