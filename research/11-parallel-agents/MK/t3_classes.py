# condition de classe seule vs realisabilite exacte, sur les 44 classes et des (y,z) varies
import random, itertools, collections
from mklib import *
random.seed(3)
reps={}
for c in itertools.product(range(CYC[0]),range(CYC[1])):
    X=X_of_ideal(ideal_in_class(c)); assert det(X)==-1 and tr(X)==x0
    reps[cls(ideal_of_X(X))]=X
print('classes representees',len(reps))
st=collections.Counter(); ex=[]
for _ in range(400):
    y=random.choice([3,4,5,6,7,10,11,14,18,34,62,99,-5,-34]); z=random.randint(-3000,3000)
    if (z-y)%2: z+=1
    if gram(x0,y,z)==0: continue
    for c,X in reps.items():
        a=bool(realise(X,y,z)); b=classcond(X,y,z)
        st[(a,b)]+=1
        if a!=b and len(ex)<5: ex.append((c,y,z,a,b))
print('(realisable, cond. de classe) :',dict(st)); print('exemples de desaccord',ex)
