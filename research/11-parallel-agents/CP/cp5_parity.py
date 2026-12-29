"""m pair, contenu(q_E) impair : verifie n = 2 mod 4 pour tous les c admissibles (boite N<=40) ; liste les mots
(m = 2 mod 4, g pair) n'ayant qu'une cle T."""
import ast
from cplib import *
from cp1_check import run
rows=[l.rstrip('\n').split('\t') for l in open('../F/f1_census.tsv')][1:]
nw=0; bad=0; tot=0; single=[]
for r in rows:
    m=int(r[0]); w=ast.literal_eval(r[1]); w=w if isinstance(w,tuple) else (w,)
    if m%2: continue
    E,A,_,t=data(w); g=content(qE(E))
    if g%2==1:
        nw+=1
        for N in range(0,41):
            for e in range(-3*max(N,1),3*max(N,1)+1):
                if N==0 and e<=0: continue
                F=admissible(A,m,(e,N))
                if F is None: continue
                n,Y=nY(A,m,(e,N),F); tot+=1; bad+= (n%4!=2 and n%4!=-2%4)
    elif m%4==2:
        ok,cnt,keysT,gcds,b=run(w,40,verbose=False)
        if len(keysT)==1: single.append((m,w,cnt,keysT))
print('mots m pair g impair',nw,'c testes',tot,'n non = 2 mod 4 :',bad)
print('mots m=2 mod 4, g pair, une seule cle T :',single)
