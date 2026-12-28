from collections import Counter
from fams import *
from core import D,cf,strip,nrm
R=pickle.load(open('hits.pkl','rb'))
def orb(a,s):
    i=pow(a,-1,s); return min(a%s,s-a%s,i,s-i)
k=lambda s,a,b:(s,orb(a,s),orb(b,s))
fam={}
def addf(n,A,B):
    P,q=1,0
    def e(c):
        P,q=1,0
        for t in reversed(c):P,q=t*P+q,P
        return P,q
    s,a=e(A);t,b=e(B); assert s==t
    if 3<s<30000: fam.setdefault(k(s,a%s,b%s),n)
for P in range(2,80):
    n=P-1
    for z in range(0,n): addf('F4',[n,1,z,n-1-z,1,n],[n+1,n-1-z,1,z,n+1])
    for z in range(0,P-1): addf('F9',[P-1,P,1,z,P-2-z,1,P-2,P+1],[P-1,P+1,P-2-z,1,z,P-1,P+1])
    addf('F6',[P-1,P,1,P-1,P,P+1],[P-1,P,P+2,P-1,P+1]); addf('F8',[P-1,P+2,P-1,1,P-2,P+1],[P-1,P+1,P+2,P-2,P+1])
    if P>=3: addf('F2',[P+1,P-1,1,P-1],[P,P+2,P-1])
    for z in range(1,200): addf('F3',[P,z,1,z+P-1,1,P-1],[P,z+P+1,z,1,P-1])
cls={}
for s,a,m in R: cls.setdefault(k(s,a,a-m),(m,a))
for lim in (3000,30000):
    print(lim,Counter((v[0],fam.get(q,'-')) for q,v in cls.items() if q[0]<lim))
    print(lim,Counter(fam.get(q,'-') for q,v in cls.items() if q[0]<lim))
left=sorted((q[0],v) for q,v in cls.items() if q not in fam)
for s,(m,a) in left:
    if s<3000 or m>=4: 
        t=min((strip(X,Y) for X in nrm(cf(a,s)) for Y in nrm(cf(a-m,s))),key=lambda t:len(t[1])+len(t[2])); print(m,s,*t)
