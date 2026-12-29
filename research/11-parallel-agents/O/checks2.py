# Verifs : (1) E et E^-1 preservent l'admissibilite ; (2) loi parabolique pour c0 aleatoires (jumelles + fertiles) ;
# (3) iota sur les 17 orbites 1680 -> orbites 4800 ? ; (4) fertiles : P_{z} symetrie pour TOUS les zeros z trouves
import pickle, math, sys, random
from fastd2 import D2
sys.path.insert(0,'../C'); from lib import Eof
from fractions import Fraction as Fr
from collections import Counter
def nrm(v): return v if v[1]>0 or (v[1]==0 and v[0]>0) else (-v[0],-v[1])
def setup(w,m):
    E=Eof(w); dt=E[0]*E[3]-E[1]*E[2]; Ei=(E[3]*dt,-E[1]*dt,-E[2]*dt,E[0]*dt); A=(E[0]-1,E[1],E[2],E[3]-1)
    def adm(e,N):
        e,N=nrm((e,N)); p=A[0]*e+A[1]*N; q=A[2]*e+A[3]*N
        return N>0 and math.gcd(e,N)==1 and p%m==0 and q%m==0 and math.gcd(p,q)==m
    return E,Ei,adm,D2(E,m)
def act(M,c): return nrm((M[0]*c[0]+M[1]*c[1],M[2]*c[0]+M[3]*c[1]))
def law(d2,c0,S,ks=(1,2,3,-1)):
    a,b=c0; v0=d2(a,b); bad=0; betas=[]
    for e,N in S:
        t=e*b-N*a; bb=set()
        for k in ks:
            P=(1+k*a*b,-k*a*a,k*b*b,1-k*a*b); x=act(P,(e,N))
            r=d2(*x)-d2(e,N)-v0*k*k*t*t
            bb.add(Fr(r, v0*k*t) if v0 else (0 if r==0 else None))
        if len(bb)!=1 or None in bb: bad+=1
        else: betas.append(((e,N),bb.pop()))
    if v0 and len(betas)>=2:
        (f1,b1),(f2,b2)=betas[0],betas[1]; det=f1[0]*f2[1]-f2[0]*f1[1]
        X=(b1*f2[1]-b2*f1[1])/det; Y=(f1[0]*b2-f2[0]*b1)/det
        bad+=sum(1 for f,bt in betas if bt!=X*f[0]+Y*f[1]); lin=(X,Y, X*a+Y*b)
    else: lin=None
    return bad,lin
for w,m in (((1,9,11,2,2),28),((2,2,5,5,5),28),((1,3,8,3,6),27),((1,4,8,3,5),28)):
    E,Ei,adm,d2=setup(w,m)
    G=pickle.load(open('gen_%s_1500.pkl'%'-'.join(map(str,w)),'rb'))['orb']
    random.seed(21); S=[(e,N) for v,e,N in random.sample(G,150)]
    ok=sum(adm(*act(E,c)) and adm(*act(Ei,c)) for c in S)
    print(w,'(1) E.c et E^-1.c admissibles :',ok,'/150 ; |d2| conserve :',sum(abs(d2(*act(E,c)))==abs(d2(*c)) for c in S),'/150')
    C0=[(e,N) for v,e,N in random.sample(G,12)]
    res=[law(d2,c0,S[:40]) for c0 in C0]
    print('   (2) loi parabolique (40 c x 4 k) pour 12 c0 aleatoires : echecs',[r[0] for r in res],' l(f0)=',[str(r[1][2]) if r[1] else '-' for r in res])
    Z=[(e,N) for v,e,N in G if v==0]
    if Z:
        okz=[law(d2,z,S[:30])[0] for z in Z]
        print('   (4) zeros z : P_z conserve d2 exactement (30 c x 4 k) pour',sum(1 for x in okz if x==0),'/',len(Z),'zeros')
