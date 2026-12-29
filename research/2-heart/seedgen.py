import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
# Pour une graine (g1,g2) [X = rho(g1)K0 - rho(g2), X(1) = (m,t;0,m)] : ensemble admissible (test direct sur les pointes),
# coincidences engendrees A=g'^-1 g1 g~ S T, B=g'^-1 g2 g, comparees aux hits de la meme classe E.
import sys,pickle
sys.path.insert(0,_os.path.join(RES,'3-lambda')); sys.path.insert(1,_os.path.join(RES,'1-slope-and-core'))
from math import gcd,isqrt
from fractions import Fraction as Fr
import c as C59
from cls import cyc,E_of,mul
from slope import eq
P=C59.P; CU=C59.CU; rho=C59.rho
inv=lambda M:(M[3],-M[1],-M[2],M[0]); W=(0,1,1,0); S=(0,-1,1,0); T=(1,1,0,1)
def ecls(E): r=cyc(E); return (E[0]+E[3],)+tuple(r)
def gof(e,N):
    if N==0: return (1,0,0,1)
    if N<0: e,N=-e,-N
    d=pow(e%N,-1,N) if N>1 else 0; b=(e*d-1)//N; return (e,b,N,d)
def orb(a,s): i=pow(a,-1,s); return min(a%s,s-a%s,i,s-i)
R=pickle.load(open(_os.path.join(RES,'1-slope-and-core/hits.pkl'),'rb'))
def run(seed,NM,SM=30000):
    m,t,z,x,j=seed
    # reconstruire g1,g2 comme dans c.py
    v=t*z-2; Ssum=v//m-m; w=Ssum-x; y=(x*w-1)//z; g2=(x,y,z,w); M1=(x+m,y+t,z,w+m); g1=(M1[1],M1[0],M1[3],M1[2])
    Eseed=ecls(mul(mul(inv(g2),g1),W))
    target={(s,orb(a,s),orb(a-mm,s)) for s,a,mm in R if ecls(E_of(a,a-mm,s))==Eseed}
    Xs=[C59.X(g1,g2,j,uu) for uu in CU]
    adm=[]
    for N in range(1,NM+1):
        for e in range(N):
            if gcd(e,N)>1: continue
            f=Fr(e,N)+Fr(t,m)
            ok=True
            for Xm,uu in zip(Xs,CU):
                vv=rho(gof(e,N),uu); ww=rho(gof(f.numerator,f.denominator),uu)
                p0=(Xm[0]*vv[0]+Xm[1]*vv[2])%P; p1=(Xm[2]*vv[0]+Xm[3]*vv[2])%P
                if (p0*ww[2]-p1*ww[0])%P: ok=False;break
            if ok: adm.append((e,N))
    adm.append((1,0))
    got=set(); bad=0
    for e,N in adm:
        K=range(-isqrt(SM)-m-5,isqrt(SM)+m+6) if N>0 else [0]
        for k in K:
            if N>0 and k*N*N>10*SM and False: pass
            e2=e+k*N
            g=gof(e2,N); f=Fr(e2,N)+Fr(t,m) if N else None
            gp=gof(f.numerator,f.denominator) if N else (1,0,0,1)
            if N==0: gp=(1,0,0,1)
            A=mul(mul(mul(mul(inv(gp),g1),mul(mul(W,g),W)),S),T); B=mul(mul(inv(gp),g2),g)
            s=A[2]
            if s<0: A=tuple(-q for q in A); B=tuple(-q for q in B); s=-s
            if not 3<s<SM or B[2]!=s: continue
            a,b=A[0]%s,B[0]%s
            if gcd(a,s)>1 or gcd(b,s)>1: continue
            if eq(a,b,s) or eq(s-a,s-b,s): got.add((s,orb(a,s),orb(b,s)))
            else: bad+=1
    return Eseed,len(adm),got,target,bad
if __name__=='__main__':
    for seed,NM in [((6,2,-5,1,0),int(sys.argv[1])),((3,1,5,4,0),int(sys.argv[1])),((4,2,5,4,0),int(sys.argv[1])),((3,1,-1,0,0),int(sys.argv[1]))]:
        E,na,got,tg,bad=run(seed,NM)
        print('graine',seed,'classe',E,'pointes admissibles N<=%d:'%NM,na,'| classes de hits de cette classe E:',len(tg),'retrouvees',len(got&tg),'hors cible',len(got-tg),'paires non exactes(non normalisees)',bad,flush=True)

def extra():
    for seed in [(6,2,-5,1,0),(3,1,5,4,0),(4,2,5,4,0)]:
        E,na,got,tg,bad=run(seed,60); print(seed,sorted(got-tg))
