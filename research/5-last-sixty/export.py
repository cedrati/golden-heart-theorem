import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
import sys; sys.path[:0]=[_os.path.join(RES,'3-lambda'),_os.path.join(RES,'1-slope-and-core')]
import pickle, c as C
info=pickle.load(open(_os.path.join(RES,'5-last-sixty/data/info60.pkl'),'rb')); f=open('in.txt','w')
print(len(info),'non commutants / sans graine :',[(s,b and b[3]) for s,b in info if not b or not b[3]])
f.write("%d %d\n"%(C.CU[0][0],C.CU[1][0]))
for s,b in info:
    if not b or not b[3]: continue
    step,am,_,_,g1,g2,m,t,s0=b; X=[C.X(g1,g2,0,uu) for uu in C.CU]
    f.write("%d %d %d %d %s\n"%(s,step,m,t," ".join(str(v) for x in X for v in (x[0],x[1],x[3]))))
