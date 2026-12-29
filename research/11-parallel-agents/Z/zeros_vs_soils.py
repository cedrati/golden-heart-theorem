# Dans les classes fertiles : pour chaque c admissible de hauteur <= H avec d2(c)=0, D_c est-il identiquement nul ?
# Sinon, on note d3 (coefficient de (u-1)^3).  Sortie : zeros_vs_soils.txt
import os,sys,math
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(HERE,'..','C')); sys.path.insert(0,os.path.join(HERE,'..','O'))
from lib import Eof,Mof,Dc,readtsv,BASE
from fastd2 import D2
H=int(sys.argv[1]) if len(sys.argv)>1 else 200
amax=int(sys.argv[2]) if len(sys.argv)>2 else 20
rows=[r for r in readtsv(BASE+'classes.tsv') if len(r)>2 and r[2]=='GIVES' and int(r[0])<=amax]
out=open(os.path.join(HERE,'zeros_vs_soils_%d_%d.txt'%(H,amax)),'w')
tot0=totsoil=totbad=0
def taylor(L):
    # coefficients de D en (u-1): D(u)=u^s p(u)
    from sympy import symbols, Poly, expand
    x=symbols('x'); c=L.coeffs(); s=L.s
    expr=sum(ci*(1+x)**(i+s) if i+s>=0 else 0 for i,ci in enumerate(c))
    if s<0: expr=sum(ci*(1+x)**(i) for i,ci in enumerate(c)); # u^s unit: d2 unchanged, d3 shifts by s*d2 (=0 when d2=0)
    p=Poly(expand(expr),x).all_coeffs()[::-1]
    return p[:5]
for r in rows:
    w=tuple(map(int,r[1].split())); E=Eof(w); m=math.isqrt(-(E[0]+E[3]))
    if m*m!=-(E[0]+E[3]) or m<=2: continue
    M=Mof(E); d=D2(E,m); n0=nsoil=0; bad=[]
    A=(E[0]-1,E[1],E[2],E[3]-1)
    for N in range(1,H+1):
        for e in range(-H,H+1):
            if math.gcd(e,N)!=1: continue
            p=A[0]*e+A[1]*N; q=A[2]*e+A[3]*N
            if p%m or q%m or math.gcd(p,q)!=m: continue
            if d(e,N)!=0: continue
            n0+=1
            D,_=Dc(E,m,M,e,N)
            if D.iszero(): nsoil+=1
            else: bad.append((e,N,taylor(D)))
    tot0+=n0; totsoil+=nsoil; totbad+=len(bad)
    print(r[0],w,'m',m,'zeros d2',n0,'dont D==0',nsoil,'autres',bad[:5],file=out,flush=True)
print('TOTAL zeros d2',tot0,'D==0',totsoil,'d2=0 mais D!=0',totbad,file=out,flush=True)
