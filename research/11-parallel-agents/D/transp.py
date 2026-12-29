import sys; sys.path.insert(0,'/tmp/agents/D')
from lib import *; from brute import sols
from fractions import Fraction as Fr
def fr(e,N): return 'inf' if N==0 else Fr(e,N)
for w in [(1,2,6,1,3),(1,1,7),(1,3,1,6,2)]:
    E=Eof(w); ET=(E[0],E[2],E[1],E[3])
    A=set(fr(e,N) for e,N,_ in sols(E,25)); B=set(fr(e,N) for e,N,_ in sols(ET,25))
    maps={'c':lambda c:c,'-c':lambda c:-c,'1/c':lambda c:1/c,'-1/c':lambda c:-1/c}
    for nm,f in maps.items():
        img=set(f(c) for c in A if c!='inf' and c!=0)
        print(w,nm,'|A|',len(A),'|B|',len(B),'overlap',len(img&B))
