import sys,time; sys.path.insert(0,'/tmp/agents/C')
from fam import *
K=int(sys.argv[1]); B=int(sys.argv[2]); per=int(sys.argv[3])
L=[(24, (1, 1, 2, 3, 4, 1, 5)), (15, (1, 1, 1, 9, 7)), (24, (1, 1, 2, 1, 6, 3, 3)), (24, (1, 1, 5, 1, 4, 3, 2)), (15, (1, 1, 1, 7, 9)), (24, (1, 1, 3, 3, 6, 1, 2)), (18, (1, 1, 1, 2, 2, 2, 6)), (18, (1, 1, 1, 6, 2, 2, 2)), (31, (1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2))]
for m,w in L:
    t=time.time(); res=None
    for i in range(len(w)):
        n,h=test(w[i:]+w[:i],per*len(w),K,B)
        if h: res=(i,h[:2]); break
    print(m,w,res,'%.0fs'%(time.time()-t),flush=True)
