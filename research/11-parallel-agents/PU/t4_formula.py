from pulib import *
import random
random.seed(5)
for f in ['1-9-11-2-2_100000000000','2-2-5-5-5_1000000000','1-4-8-3-5_1000000000','1-1-1-2-1-2-1-2-6_1000000000','1-27-27_1000000000']:
    L=[tuple(map(int,l.split())) for l in open('../S2/small_%s.txt'%f)]
    bad=0; S=random.sample(L,min(3000,len(L)))
    for n,Y,dd in S:
        g=gamb(n,Y); 
        # representants differents : g T^k
        k=random.randrange(-5,6); g=mul(g,(1,k,0,1))
        bad+= d2g(g)!=dd
        r=rofg(g); bad+= (r-2*pow(n,-1,m))%m!=0
    print(f,len(S),'echecs',bad)
