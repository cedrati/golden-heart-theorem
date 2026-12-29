# Hypothese affine : d2(P_{c0} c) - (+-)d2(c) = d2(c0) * phi(c) ?  (c0 admissible non nul ; P parabolique primitive en c0)
import sys,math,pickle,random
from fastd2 import D2
sys.path.insert(0,'../C'); from lib import Eof
from collections import Counter
def run(w,m,c0s,X=1500):
    E=Eof(w); A=(E[0]-1,E[1],E[2],E[3]-1); d2=D2(E,m)
    def adm(e,N):
        p=A[0]*e+A[1]*N; q=A[2]*e+A[3]*N
        return N>0 and math.gcd(e,N)==1 and p%m==0 and q%m==0 and math.gcd(p,q)==m
    G=pickle.load(open('gen_%s_%d.pkl'%('-'.join(map(str,w)),X),'rb'))
    random.seed(3); S=random.sample(G['orb'],300)
    for a,b in c0s:
        if not adm(a,b): print(w,(a,b),'c0 non admissible'); continue
        v0=d2(a,b); P=(1+a*b,-a*a,b*b,1-a*b); C=Counter(); ex=[]
        for _,e,N in S:
            x,y=P[0]*e+P[1]*N,P[2]*e+P[3]*N
            if y<0: x,y=-x,-y
            if not adm(x,y): C['non adm']+=1; continue
            d1=d2(e,N); dd=d2(x,y)
            r=[(s, (dd-s*d1)//v0) for s in (1,-1) if (dd-s*d1)%v0==0]
            C['divisible' if r else 'non divisible']+=1
            if len(ex)<6: ex.append((e,N,d1,dd,r, (e*b-N*a)))
        print(w,'c0=%d/%d d2(c0)=%d'%(a,b,v0),dict(C)); [print('    ',t) for t in ex]
run((2,2,5,5,5),28,[(3,4),(-11,4),(1,6)])
run((1,9,11,2,2),28,[(17,15),(-5,17),(-1,9),(65,59)])
