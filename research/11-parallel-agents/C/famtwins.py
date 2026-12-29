import sys,time; sys.path.insert(0,'/tmp/agents/C')
from fam import *
K=int(sys.argv[1]); B=int(sys.argv[2]); per=int(sys.argv[3])
for base in [(1,9,11,2,2),(1,2,2,11,9)]:
    for i in range(5):
        w=base[i:]+base[:i]; t=time.time()
        n,h=test(w,per*5,K,B)
        print(w,'K',K,'B',B,'profondeur',per*5,'candidats admissibles',n,'zeros mod p',h,'%.0fs'%(time.time()-t),flush=True)
