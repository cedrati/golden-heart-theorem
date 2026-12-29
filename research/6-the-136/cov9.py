import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
import sys; sys.path[:0]=[_os.path.join(RES,'3-lambda'),_os.path.join(RES,'1-slope-and-core'),_os.path.join(RES,'2-heart'),_os.path.join(RES,'0-shared/doree')]
import pickle,c as C
from fractions import Fraction as Fr
from math import gcd
from collections import Counter
P=C.P; CU=C.CU; mm=C.mm
out,D=pickle.load(open('p.pkl','rb'))
orb=lambda a,s:min(a%s,s-a%s,pow(a,-1,s),s-pow(a,-1,s))
def g(e,N):
    if N==0: return (1,0,0,1)
    d=pow(e%N,-1,N) if N>1 else 0; return (e,(e*d-1)//N,N,d)
def im(A,B): return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
iv=lambda M:(M[3],-M[1],-M[2],M[0]); mv=lambda M:(M[3],-M[1]%P,-M[2]%P,M[0])
allk=set(D); got=set()
for K,n,s0,a0,m,M,t,step,com,g1,g2 in [o for o in out if o[4]==9][:2]:
    Xs=[C.X(g1,g2,0,uu) for uu in CU]
    def test(e,N):
        f=Fr(e,N)+Fr(t,M)
        if f.denominator!=N: return 0
        r=2
        for X,uu in zip(Xs,CU):
            A,B=C.rho(g(e,N),uu),C.rho(g(f.numerator,N),uu)
            p=((X[0]*A[0]+X[1]*A[2])%P,X[3]*A[2]%P)
            if (p[0]*B[2]-p[1]*B[0])%P: return 0
            T=(uu[0],1,0,uu[1])
            if mm(X,mm(mm(A,T),mv(A)))!=mm(mm(mm(B,T),mv(B)),X): r=1
        return r
    pts=[];gens=[]
    for N in range(step,200*step,step):
        for e in range(N):
            if gcd(e,N)==1:
                r=test(e,N)
                if r: pts.append((e,N))
                if r==2 and N<=40*step: gens.append((e,N))
    def case(e,N):   # coincidence attached to the cusp x=e/N
        f=(1,0) if N==0 else (lambda q:(q.numerator,q.denominator))(Fr(e,N)+Fr(t,M)); gp=iv(g(*f)) if N else (1,0,0,1)
        h=im(gp,g1); a,s=h[0]*N+h[1]*e,h[2]*N+h[3]*e; q=im(gp,g2); b,s2=q[0]*e+q[1]*N,q[2]*e+q[3]*N
        if s<0: a,s,b,s2=-a,-s,-b,-s2
        return a,b,s,s2
    # orbits under <T,P_c>, denominators up to BB
    BB=600*step; Gm=[(1,1,0,1),(1,-1,0,1)]
    for e,N in gens:
        h=g(e,N); p=im(im(h,(1,1,0,1)),iv(h)); Gm+=[p,iv(p)]
    def orbit(x):
        S={x};F=[x]
        while F:
            Z=[]
            for e,N in F:
                for q in Gm:
                    y=(q[0]*e+q[1]*N,q[2]*e+q[3]*N)
                    if y[1]<0: y=(-y[0],-y[1])
                    if y[1]>BB: continue
                    y=(y[0]%y[1],y[1]) if y[1] else (1,0)
                    if y not in S: S.add(y);Z.append(y)
            F=Z
        return S
    target={k for k,v in D.items() if any(True for r in v)}; mine=set(); starts=0; left=[(1,0)]+pts; seen=set(); nb=0; bad=0
    for x in left:
        if x in seen: continue
        O=orbit(x); seen|=O; starts+=1
        for y in O:
            R=abs(y[1]); w=int((40000/(abs(M)*max(1,R)**2+1))**.5*3)+4   # s is quadratic in the translate
            for kk in range(-w-6,w+7):
                a,b,s,s2=case(y[0]+kk*y[1],y[1]) if y[1] else case(1,0)
                if s==s2 and 3<s<30000 and gcd(a,s)==1 and gcd(b,s)==1:
                    mine.add((s,orb(a,s),orb(b,s)))
    print('m',m,'graine',(s0,a0,a0-m),'cas de la classe',n,'| generateurs',len(gens),gens[:4],'| departs',starts,'| retrouves',len(mine&target),'| engendres sous 30000:',len(mine),flush=True); got|=mine&target
print('TOTAL',len(got),'/',len(allk)); print('manquants',sorted(k[0] for k in allk-got)[:20])
