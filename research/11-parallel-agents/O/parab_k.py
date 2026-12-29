# Loi observee : d2(P^k c) = s_k*d2(c) + d2(c0)*(k^2 t^2 + k t beta)?  (P = parabolique primitive en c0, t = det(f,v0))
import sys,math,pickle,random
from fastd2 import D2
sys.path.insert(0,'../C'); from lib import Eof
from collections import Counter
def run(w,m,c0s,ns=200):
    E=Eof(w); A=(E[0]-1,E[1],E[2],E[3]-1); d2=D2(E,m)
    G=pickle.load(open('gen_%s_1500.pkl'%'-'.join(map(str,w)),'rb'))
    random.seed(7); S=random.sample(G['orb'],ns)
    for a,b in c0s:
        v0=d2(a,b); C=Counter(); ex=[]
        for _,e,N in S:
            t=e*b-N*a; vals=[]
            for k in range(0,5):
                P=(1+k*a*b,-k*a*a,k*b*b,1-k*a*b)
                x,y=P[0]*e+P[1]*N,P[2]*e+P[3]*N
                if y<0: x,y=-x,-y
                vals.append(d2(x,y))
            # signe : on compare avec d2(c) ; on cherche beta
            d0=vals[0]; ok=True; betas=set(); signs=[]
            for k in range(1,5):
                found=False
                for s in (1,-1):
                    r=vals[k]-s*d0
                    if v0 and r%v0==0:
                        ph=r//v0 - k*k*t*t
                        if ph%(k*t)==0: betas.add(ph//(k*t)); signs.append(s); found=True; break
                if not found: ok=False
            C['loi k^2t^2+k t beta, beta constant' if ok and len(betas)==1 else ('ok mais beta varie' if ok else 'echec')]+=1
            if len(ex)<4: ex.append((e,N,t,betas,signs))
        print(w,(a,b),'d2(c0)=',v0,dict(C),ex)
run((1,9,11,2,2),28,[(17,15),(-1,9),(-43,219)])
run((2,2,5,5,5),28,[(1,6)])
