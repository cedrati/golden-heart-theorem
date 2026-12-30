# structure de l'ensemble R(y,z) des classes realisables ; lien avec les genres
import random, itertools, collections
from mklib import *
random.seed(4)
reps={}
for c in itertools.product(range(CYC[0]),range(CYC[1])):
    X=X_of_ideal(ideal_in_class(c)); reps[cls(ideal_of_X(X))]=X
def genus(X):
    N=int(pari.idealnorm(bnf,ideal_of_X(X)))
    # caractere de genre chi_p(N a) pour p | D (N a premier a p choisi : on remplace par un ideal equivalent)
    return N
def chi(X):
    I=ideal_of_X(X)
    # ideal equivalent de norme premiere a D
    for k in range(200):
        J=pari.idealmul(bnf,I,pari.idealhnf(bnf,pari('(%d)+w'%k)))
        N=int(pari.idealnorm(bnf,J))
        if math.gcd(N,DD)==1: return tuple(pari.kronecker(N,p) for p in (5,73,421))
CHI={c:chi(X) for c,X in reps.items()}
print('genres :',collections.Counter(CHI.values()))
stat=collections.Counter(); tab=[]
for _ in range(150):
    y=random.choice([3,5,6,10,14,18,34,62,-34]); z=random.randint(-5000,5000)
    if (z-y)%2: z+=1
    g=gram(x0,y,z)
    if g==0: continue
    R=[c for c,X in reps.items() if realise(X,y,z)]
    C=[c for c,X in reps.items() if classcond(X,y,z)]
    cosets=collections.defaultdict(list)
    for c in C: cosets[(c[0]%11)].append(c)
    per=[sum(1 for c in v if c in R) for v in cosets.values()]
    gens=set(CHI[c] for c in R)
    c0=(z+392*y)
    stat[(tuple(sorted(per)),len(gens))]+=1
    tab.append((y,z,g,len(R),len(C),gens, tuple(pari.kronecker(c0*c0//4 if c0%2==0 else c0, p) for p in (5,73,421))))
print('(realisables par coset de G[2] dans C, nb de genres de R) :',dict(stat))
for t in tab[:12]: print(t)
