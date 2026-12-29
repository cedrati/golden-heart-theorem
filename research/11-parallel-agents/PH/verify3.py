from phlib import *
import random
random.seed(1); bad=0; n=0
cs=list(range(46,130))+[random.randrange(130,400) for _ in range(20)]
for c in cs:
    As=[a for a in range(1,c) if gcd(a,c)==1]
    for a in random.sample(As,min(8,len(As)))+[-random.choice(As)]:
        kS,kJ,_,_=kap(a,c,3)
        n+=1
        if kS[3]!=k3S(a,c) or kJ[3]!=k3J(a,c): bad+=1; print('FAIL',a,c)
        if kS[2]!=60*c*S22i(a,c)-Fr(11,3)+Fr(2,c*c): bad+=1; print('k2 fail',a,c)
print('held-out',n,'fractions, failures',bad)
