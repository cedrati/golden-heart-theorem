import pickle,sys
from collections import Counter
o=pickle.load(open(sys.argv[1],'rb')); p=int(sys.argv[2])
CL=Counter();CM=Counter();CJ=Counter()
for x in o:
    if x['d2']==0: continue
    n=x['n']; L=int(x['d2'])//240; M=int(n*n*x['D3'])//1440
    CL[L%p]+=1; CM[M%p]+=1; CJ[(L%p,M%p)]+=1
print('L mod',p,sorted(CL.items())); print('M mod',p,sorted(CM.items())); print('joint',sorted(CJ.items()))
