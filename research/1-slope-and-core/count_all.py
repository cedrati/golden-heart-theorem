import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
import sys; sys.path.insert(0,_os.path.join(RES,'1-slope-and-core'))
from slope import eq,gcd
from collections import Counter
orb=lambda a,s:min(a%s,s-a%s,pow(a,-1,s),s-pow(a,-1,s))
C={}
for l in open('solall.txt'):
    s,a,m=map(int,l.split())
    if gcd(a,s)==1 and gcd(a-m,s)==1 and eq(a,a-m,s): C.setdefault((s,orb(a,s),orb(a-m,s)),(m,min(s%m,m-s%m)))
print(len(C),Counter(v[0] for v in C.values())); print('s=+-1',sum(v[1]==1 for v in C.values()),'autres',Counter(v for v in C.values() if v[1]!=1))
