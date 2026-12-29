import sys; sys.path.insert(0,'/tmp/agents/D')
from lib import *
from math import gcd
bs=bj=0;n=0
for s in range(1,40):
    for a in range(-s,2*s):
        if gcd(a,s)!=1: continue
        n+=1
        A=complete(a,s); Am=complete(-a,s)
        if unit_ratio(pbar(Sig_poly(A)),Sig_poly(Am)) is None: bs+=1
        if unit_ratio(pbar(J_poly(A)),J_poly(Am)) is None: bj+=1
print('pairs',n,'Sigma-bar not ~ Sigma(-b):',bs,' J-bar not ~ J(-a):',bj)
# Jones sanity: trefoil / figure eight
for (a,s) in [(1,3),(-1,3),(2,5),(1,5)]:
    print((a,s),sorted(J_poly(complete(a,s)).items()))
