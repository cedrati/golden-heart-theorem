import sys; sys.path.insert(0,'/tmp/agents/C')
from lib import *
# relations
A=mm(mm(S,T(1)),mm(S,T(1))); A=mm(A,mm(S,T(1))); print(A)
import random
for _ in range(5):
    g=gmat(random.randint(-50,50)*2+1,random.choice([7,11,13])); h=gmat(random.randint(-50,50),17)
    P=mm(rho(g),rho(h)); Q=rho(im(g,h)); print(all((P[i][j]-Q[i][j]).iszero() for i in (0,1) for j in (0,1)))
