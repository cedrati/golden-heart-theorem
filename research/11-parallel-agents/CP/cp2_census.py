"""Toutes les classes du recensement (F/f1_census.tsv) : verifie sur les c admissibles d'une boite
(a)-(f) de cp1 + la regle de parite : m pair => (n impair <=> contenu(q_E) pair) ; p impair | m => p !| n."""
import sys, ast
from cplib import *
from cp1_check import run
rows=[l.rstrip('\n').split('\t') for l in open('../F/f1_census.tsv')][1:]
Nmax=int(sys.argv[1]) if len(sys.argv)>1 else 40
tot=0; bad=[]; stats={}
for r in rows:
    m=int(r[0]); w=ast.literal_eval(r[1]); w=w if isinstance(w,tuple) else (w,)
    E,A,mm,t=data(w); assert mm==m
    g=content(qE(E))
    ok,cnt,keysT,gcds,b=run(w,Nmax,verbose=False)
    tot+=cnt
    # regle de parite / premiers impairs
    oddp=[p for p in range(3,m+1,2) if m%p==0 and all(p%q for q in range(3,p,2))]
    rule=True
    for d in gcds:
        if any(d%p==0 for p in oddp): rule=False
        if m%2==0 and ((d%2==0) != (g%2==1)): rule=False
    # cas ou (a),(b),(c),(f) echouent, ou cle T non constante
    phiok = not b and len(keysT)==1
    k=(m%2==0 and m%4==2, g%2==0)
    if not (rule and phiok) or cnt==0:
        bad.append((m,w,g,cnt,gcds,len(keysT),b[:2]))
    stats[(m%4,g%2)]=stats.get((m%4,g%2),0)+1
print('classes',len(rows),'c admissibles testes',tot)
print('stats (m mod 4, g mod 2):',stats)
print('anomalies',len(bad))
for x in bad[:40]: print(x)
other=[x for x in bad if not (x[0]%4==2 and x[2]%2==0)]
print('anomalies hors (m = 2 mod 4, g pair) :',other)
print('nb (m=2 mod 4, g pair) anormaux :',len(bad)-len(other),' ; nb de cles T distinctes :',sorted(set(x[5] for x in bad)))
