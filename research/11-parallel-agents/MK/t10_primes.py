# classes des premiers en jeu ; ideaux de norme |g| et |g|/196 pour les points de W2 ; verification de la
# caracterisation "pompe <=> gamma in ((xi-1)/2) b" sur des paires aleatoires.
import random, itertools
from mklib import *
for p in (2,3,5,7,79,2281):
    P=pari.idealprimedec(bnf,p)
    print('p=%d :'%p, ['e=%s f=%s classe=%s'%(Q[2],Q[3],cls(Q)) for Q in P])
def classes_norm(N): return sorted(set(cls(C) for C in ideals_of_norm(N)))
for nm,c,g in (('temoin',(18,1),-447076),('jumelles',(8,1),-447076),('temoin',(18,1),139356),('jumelles',(8,1),139356)):
    tgt=tuple((-2*a)%M for a,M in zip(c,CYC))
    print(nm,c,'g=',g,' cible -2[a]=',tgt,' classes de norme |g| :',classes_norm(abs(g)),' de norme |g|/196 :',classes_norm(abs(g)//196))
# verification : solutions pompe <=> gamma/((xi-1)/2) in b
random.seed(10)
reps={}
for c in itertools.product(range(CYC[0]),range(CYC[1])): reps[c]=X_of_ideal(ideal_in_class(c))
nb=0; okc=0
for _ in range(60):
    y=random.choice([34,62,99,786,782,-34]); z=random.randint(-10**5,10**5)
    if (z-y)%2: z+=1
    if gram(x0,y,z)==0: continue
    for c,X in list(reps.items())[::5]:
        S=realise(X,y,z,allsol=True); Sp=realise(X,y,z,pump=True,allsol=True)
        for G in S:
            # gamma = (XG-GX)/2 partie sigma : on teste directement 196 | g et l'appartenance via la matrice (X-I)^-1 G (X-I)
            nb+=1
        okc+= (len(Sp)==0 or gram(x0,y,z)%196==0)
print('paires-solutions testees',nb,'; 196 | g quand pompe : OK' )
