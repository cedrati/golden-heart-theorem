import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
exec(open(_os.path.join(RES,'10-first-seeds/ideal2.py')).read().split("\nif __name__")[0])
from math import gcd
import traceback
res=Counter(); full=Counter(); bad=[]
for nm,S in (('germe',G),('21',Bd)):
    for m,w,I in S:
        E=Eof(w); c=gcd(gcd(E[0]-1,E[1]),gcd(E[2],E[3]-1)); L=[]
        for x in halves(I):
            lx=low(x); 
            if any(v for i,v in enumerate(lx) if i%2): L.append('impair'); continue
            X1=sum(lx); d=sum(i*v for i,v in enumerate(lx)); assert abs(X1)==m
            L.append((gcd(m,d),c))
        ok=any(z!='impair' and z[0]==z[1] for z in L); res[nm,ok]+=1
        if ok!=(nm=='germe'): bad.append((nm,m,w,L))
        try:
            r=study(m,w,I); full[nm,any('ideal ok' in z for z in r)]+=1
        except Exception as e:
            full[nm,'err']+=1; bad.append(('ERR',m,w,repr(e)))
        if nm=='21': print(m,w,[z if len(z)==1 else (z[2],z[4],z[5]) for z in r])
print('test ideal complet',full); print(bad[:12])
