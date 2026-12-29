import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from wlib import *
from fertile import decomp
cases = [((1,9,11,2,2),28,(17,15)),((1,9,11,2,2),28,(-5,17)),((1,4,8,3,5),28,(6,5)),((1,5,3,8,4),28,(5,4)),((2,2,5,5,5),28,(5,2)),((2,2,5,5,5),28,(-5,26))]
for w,m,c in cases:
    E=Eof(w); Yh=Yh_matrix(E); d=decomp(E,m,*c,Yh)
    print(w,c,'E=',E,{k:(float(v) if not isinstance(v,tuple) else v) for k,v in d.items()})
    for x in (c,d['cp']):
        a,L,t=cf_terms(*x); print('   cf',x,a,[float(l) for l in L],float(t))
