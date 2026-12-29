import sys; sys.path.insert(0,'.')
from census import *
for w in [(1,9,11,2,2),(9,11,2,2,1),(11,2,2,1,9),(2,2,1,9,11),(2,1,9,11,2),(1,2,2,11,9),(2,2,11,9,1),(2,11,9,1,2),(11,9,1,2,2),(9,1,2,2,11),(2,2,5,5,5)]:
    E,m,verts,res=analyse(w,exact=True)
    print(w,E,'m',m,'nverts',len(verts),'adm',len(res))
    for x in res: print('   ',x)
