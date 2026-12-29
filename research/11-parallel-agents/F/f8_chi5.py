"""Caractere de genre chi_5 de la classe T (m premier a 5) et condition necessaire 5 | 12 n (n^2-1) de d2=0.
Si chi_5 = -1, tout n premier a 5 de la classe est = +-2 mod 5, donc une sol a 5 | n."""
from flib import *
sys.path.insert(0, os.path.join(HERE,'..','T'))
from tlib import triples, setup
from collections import Counter
rows=readtsv(os.path.join(BASE,'classes.tsv'))
coin={(int(r[0]),tuple(int(x) for x in r[1].split())):int(r[2]) for r in readtsv(os.path.join(BASE,'coincidences.tsv'))}
stat=Counter(); bad=[]
for r in rows:
    m=int(r[0]); w=tuple(int(x) for x in r[1].split()); st=r[2]
    if m%5==0: continue
    t=-m*m-2; D=t*t-4*m*m; chis=set()
    for rr in triples(w,10):
        n,A,B=abs(rr['n']),rr['A'],rr['B']
        if n<=1 or n%5==0: continue
        sig=(A[0]-B[0])//m; Y=(sig*B[0])%n
        # chi_5 via le nombre represente : n lui-meme (forme [n, ., .])
        chis.add(pow(n,2,5) and (1 if n%5 in (1,4) else -1))
        if len(chis)>1 or len(chis)==1 and len(chis)==1 and rr['N']>6: break
    if not chis: stat[(st,'pas de n')]+=1; continue
    assert len(chis)==1,(m,w,chis)
    chi=chis.pop(); stat[(st,chi)]+=1
    if st=='GIVES':
        s=abs(coin[(m,w)]); stat[('GIVES',chi,'5|n_sol',s%5==0)]+=1
    if st=='OPEN': print('OPEN',w,'chi5',chi)
for k in sorted(stat,key=str): print(k,stat[k])
