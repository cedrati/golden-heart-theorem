# Test : la parabolique P0 fixant un zero c0=e0/N0 (P0 f = f + det(f,v0) v0) preserve-t-elle admissibilite et |d2| ?
import sys,math,pickle,random
from fastd2 import D2
sys.path.insert(0,'../C'); from lib import Eof
from collections import Counter
def run(w,m,c0,X=1500,ks=(1,2,3,4,7,14,28)):
    E=Eof(w); A=(E[0]-1,E[1],E[2],E[3]-1); d2=D2(E,m)
    def adm(e,N):
        p=A[0]*e+A[1]*N; q=A[2]*e+A[3]*N
        return N>0 and math.gcd(e,N)==1 and p%m==0 and q%m==0 and math.gcd(p,q)==m
    G=pickle.load(open('gen_%s_%d.pkl'%('-'.join(map(str,w)),X),'rb'))
    random.seed(1); S=random.sample(G['orb'],400)
    a,b=c0
    for k in ks:
        P=(1+k*a*b,-k*a*a,k*b*b,1-k*a*b)
        C=Counter()
        for v,e,N in S:
            x,y=P[0]*e+P[1]*N,P[2]*e+P[3]*N
            if y<0: x,y=-x,-y
            if not adm(x,y): C['non adm']+=1; continue
            C['|d2| egal' if abs(d2(x,y))==v else 'different']+=1
        zs=[(e,N) for v,e,N in G['orb'] if v==0]; Cz=Counter()
        for e,N in zs:
            x,y=P[0]*e+P[1]*N,P[2]*e+P[3]*N
            if y<0: x,y=-x,-y
            Cz['adm, d2=0' if adm(x,y) and d2(x,y)==0 else ('adm, d2!=0' if adm(x,y) else 'non adm')]+=1
        print(w,'c0=%d/%d'%c0,'k=',k,'echantillon:',dict(C),' zeros:',dict(Cz))
run((2,2,5,5,5),28,(5,2))
run((1,3,8,3,6),27,(5,4))
run((1,4,8,3,5),28,(6,5))
