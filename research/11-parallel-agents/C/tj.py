import sys; sys.path.insert(0,'/tmp/agents/C')
from jet2 import *
E=Eof((1,9,11,2,2)); M=Mj(E)
for c in [(-13,5),(-1,9),(-23,11),(5,11),(17,15)]: print(c,d2(E,28,M,*c))
