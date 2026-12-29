# Le partenaire c' = (A/m) c : est-il admissible, et |d2(c')| vs |d2(c)| ?
import pickle
from common import *
from collections import Counter
E=(-575,-232,-518,-209); m=28
g,V=pickle.load(open('../C/vals_1_9_11_2_2_1000.pkl','rb'))
C=Counter(); ex=[]
for d,e,N,cp in V[:3000]:
    a,b=cp
    if b<=0: C['b<=0']+=1; continue
    if not adm(E,m,a,b): C['cp non adm']+=1; continue
    d2p=d2form(E,m,a,b)
    C['cp adm, |d2| egal' if abs(d2p)==abs(d) else 'cp adm, different']+=1
    if len(ex)<8: ex.append((e,N,d,a,b,d2p))
print(C); print(ex)
