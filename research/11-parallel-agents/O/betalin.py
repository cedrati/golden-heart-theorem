# beta(c;c0) est-il lineaire en f=(e,N) ?  beta = x*e + y*N  (exact, en rationnels)
import sys,math,pickle,random
from fastd2 import D2
sys.path.insert(0,'../C'); from lib import Eof
from fractions import Fraction as Fr
def run(w,m,c0s):
    E=Eof(w); d2=D2(E,m); A=(E[0]-1,E[1],E[2],E[3]-1)
    G=pickle.load(open('gen_%s_1500.pkl'%'-'.join(map(str,w)),'rb'))
    random.seed(4); S=[(e,N) for v,e,N in random.sample(G['orb'],200)]
    for a,b in c0s:
        P=(1+a*b,-a*a,b*b,1-a*b); v0=d2(a,b)
        def beta(e,N):
            t=e*b-N*a; x,y=P[0]*e+P[1]*N,P[2]*e+P[3]*N
            if y<0: x,y=-x,-y
            r=d2(x,y)-d2(e,N); return Fr(r-v0*t*t, v0*t) if v0 else Fr(r, t)
        (e1,N1),(e2,N2)=S[0],S[1]; b1,b2=beta(e1,N1),beta(e2,N2)
        det=e1*N2-e2*N1; x=(b1*N2-b2*N1)/det; y=(e1*b2-e2*b1)/det
        bad=sum(1 for e,N in S if beta(e,N)!=x*e+y*N)
        print(w,'c0=%d/%d d2(c0)=%d : beta = %s*e + %s*N ; echecs %d/200'%(a,b,v0,x,y,bad), ' (x*a+y*b=%s)'%(x*a+y*b))
run((1,9,11,2,2),28,[(17,15),(-5,17),(-1,9),(65,59),(-43,219)])
run((2,2,5,5,5),28,[(1,6),(5,2)])
run((1,3,8,3,6),27,[(5,4)])
