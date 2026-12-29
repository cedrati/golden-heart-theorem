# phi(c) = (d2(Pc)-d2(c))/d2(c0) : dependance en t = det(f, v0), et en t' = det(f', v0') (partenaires)
import sys,math,pickle,random
from fastd2 import D2
sys.path.insert(0,'../C'); from lib import Eof
import numpy as np
w,m=(1,9,11,2,2),28
E=Eof(w); A=(E[0]-1,E[1],E[2],E[3]-1); d2=D2(E,m)
def part(e,N):
    p=(A[0]*e+A[1]*N)//m; q=(A[2]*e+A[3]*N)//m
    return (p,q)
G=pickle.load(open('gen_1-9-11-2-2_1500.pkl','rb'))
random.seed(3); S=random.sample(G['orb'],300)
for a,b in [(17,15),(-1,9)]:
    v0=d2(a,b); P=(1+a*b,-a*a,b*b,1-a*b); a2,b2=part(a,b)
    rows=[]
    for _,e,N in S:
        x,y=P[0]*e+P[1]*N,P[2]*e+P[3]*N
        if y<0: x,y=-x,-y
        phi=(d2(x,y)-d2(e,N))//v0
        t=e*b-N*a; p,q=part(e,N); tp=p*b2-q*a2
        rows.append((phi,t,tp))
    R=np.array(rows,float)
    for name,cols in (('t^2,t',[R[:,1]**2,R[:,1]]),('t^2,t*tp,tp^2,t,tp',[R[:,1]**2,R[:,1]*R[:,2],R[:,2]**2,R[:,1],R[:,2]])):
        Xm=np.column_stack(cols+[np.ones(len(R))]); co,res,*_=np.linalg.lstsq(Xm,R[:,0],rcond=None)
        print((a,b),name,'coef',np.round(co,4),'max resid',np.abs(Xm@co-R[:,0]).max())
    print(rows[:5])
