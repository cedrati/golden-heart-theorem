# Controle : quelles paraboliques P_{c0,k} (fixant c0=a/b, P f = f + k det(f,v0) v0) preservent admissibilite ET |d2| ?
# c0 parcourt les petites fractions ; on marque si c0 est lui-meme un zero de d2 / admissible.
import sys,math,pickle,random
from fastd2 import D2
sys.path.insert(0,'../C'); from lib import Eof
def run(w,m,X=1500,B=12,K=(1,2,4,7,14,28,56)):
    E=Eof(w); A=(E[0]-1,E[1],E[2],E[3]-1); d2=D2(E,m)
    def adm(e,N):
        p=A[0]*e+A[1]*N; q=A[2]*e+A[3]*N
        return N>0 and math.gcd(e,N)==1 and p%m==0 and q%m==0 and math.gcd(p,q)==m
    G=pickle.load(open('gen_%s_%d.pkl'%('-'.join(map(str,w)),X),'rb')) if X else None
    random.seed(2)
    S=random.sample(G['orb'],60)
    res=[]
    for b in range(1,B+1):
        for a in range(-3*b,3*b+1):
            if math.gcd(a,b)!=1: continue
            for k in K:
                P=(1+k*a*b,-k*a*a,k*b*b,1-k*a*b); ok=True; okadm=True
                for v,e,N in S:
                    x,y=P[0]*e+P[1]*N,P[2]*e+P[3]*N
                    if y<0: x,y=-x,-y
                    if not adm(x,y): ok=okadm=False; break
                    if abs(d2(x,y))!=v: ok=False; break
                if okadm:
                    res.append((a,b,k,ok, adm(a,b) and d2(a,b)==0)); break   # plus petit k preservant l'admissibilite
    print(w,m)
    for r in res: print('   c0=%d/%d  k_min(adm)=%d  |d2| preserve=%s  c0 zero=%s'%r)
for w,m in (((2,2,5,5,5),28),((1,3,8,3,6),27),((1,4,8,3,5),28),((1,9,11,2,2),28)):
    run(w,m) if w!=(1,9,11,2,2) else None
