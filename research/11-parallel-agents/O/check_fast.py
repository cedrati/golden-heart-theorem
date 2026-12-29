# verifie fastd2 contre d2form (exact) et contre le pkl (en valeur absolue, tous les 43578 points)
from common import *; from fastd2 import D2; import pickle,random,time
E=(-575,-232,-518,-209); d=D2(E,28)
g,V=pickle.load(open('../C/vals_1_9_11_2_2_1000.pkl','rb'))
random.seed(0); S=random.sample(V,1500)
print('exact vs d2form, mismatches:',sum(d2form(E,28,e,N)!=d(e,N) for v,e,N,_ in S),'/1500')
t=time.time(); print('abs vs pkl, mismatches:',sum(abs(d(e,N))!=abs(v) for v,e,N,_ in V),'/',len(V),' %.1fs'%(time.time()-t))
