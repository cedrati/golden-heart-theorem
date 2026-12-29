import sys,math,pickle; sys.path.insert(0,'/tmp/agents/C')
from pos2 import check
from collections import Counter
F=pickle.load(open('/tmp/agents/C/fert.pkl','rb'))
T=Counter(); mix=[]
for m,w,E,c,cp in F:
    C,ex=check(w,int(sys.argv[1]))
    for k,v in C.items(): T[k]+=v
    if C['mixte']: mix.append((m,w,C['mixte'],[x for x in ex if x[0]!='nondiv'][:2]))
    if C['nondiv']: T['classes_nondiv']+=1
print(T); print('classes fertiles avec mixte:',len(mix)); [print(x) for x in mix[:20]]
