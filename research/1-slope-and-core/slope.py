import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
import sys; sys.path.insert(0,_os.path.join(RES,'0-shared/mech'))
import pickle, random
from collections import Counter
from math import gcd
C=pickle.load(open(_os.path.join(RES,'0-shared/mech/census3.pkl'),'rb'))
ok=Counter(); cc=Counter(); smod=Counter()
for (s,_),L in C.items():
    for r in L:
        a,b,m=r['a'],r['b'],r['m']
        z=(m*a*b+a+b)%s==0
        t=bool(r['tor']); ok[(t,z)]+=1
        if z and t and abs(m)>=3:
            c=(m*a*b+a+b)//s; cc[(m,)]+=1; smod[(abs(m),(c*s-2*a)%abs(m))]+=1
print('(torique, congruence):',ok); 
# sufficiency, modular evaluation
P=(1<<61)-1
U=[random.randrange(2,P) for _ in range(2)]
def ev(g,u,ui):
    # rho(g) by euclid: g = prod T^n S
    (a,b),(c,d)=g; M=[1,0,0,1]
    seq=[]
    while c:
        n=a//c; seq.append(n); a,b,c,d=c,d,-(a-n*c),-(b-n*d)   # T^-n then S^-1
    # g = T^n1 S ... * (a b;0 d)
    sg=a; tail=b*a
    d_=(u-ui)%P; di=pow(d_,P-2,P)
    def T(n):
        x=pow(u,n%(P-1),P); y=pow(ui,n%(P-1),P); return x,(x-y)*di%P,y
    A,B,Cc,D=1,0,0,1
    for n in seq:
        x,q,y=T(n)
        A,B,Cc,D=A*x%P,(A*q+B*y)%P,Cc*x%P,(Cc*q+D*y)%P
        A,B,Cc,D=B,-A%P,D,-Cc%P
    x,q,y=T(tail); A,B,Cc,D=A*x%P,(A*q+B*y)%P,Cc*x%P,(Cc*q+D*y)%P
    return (A*sg%P,B*sg%P,Cc*sg%P,D*sg%P),d_
def gam(a,s):
    d=pow(a,-1,s); return ((a,(a*d-1)//s),(s,d))
def vals(a,s):
    o=[]
    for u in U:
        ui=pow(u,P-2,P); (A,B,Cc,D),d=ev(gam(a,s),u,ui); o.append(((Cc-d*D)%P,Cc,ui))
    return o
def eq(a,b,s):
    x=vals(a,s);y=vals(b,s); return all(p[0]==q[2]*q[1]%P for p,q in zip(x,y))
if __name__=='__main__':
    print('test',eq(3,2,11),eq(25,28,89),eq(234,238,751),eq(5,4,11))
    for m in range(1,8):
        sol=hit=0; by=Counter()
        for s in range(m+3,3000):
            for a in range(m+1,s):
                pass_=(m*a*(a-m)+2*a-m)%s==0
                if not pass_ or gcd(a,s)>1 or gcd(a-m,s)>1: continue
                sol+=1; h=eq(a,a-m,s); hit+=h; by[(min(s%m,m-s%m) if m>1 else 0,h)]+=1
        print('m',m,'solutions',sol,'egalites',hit,dict(by))
