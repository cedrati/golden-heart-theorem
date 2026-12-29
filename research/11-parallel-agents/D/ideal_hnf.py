import sys,itertools; sys.path.insert(0,'/tmp/agents/D')
from lib import *
import sympy as sp
from cypari import pari
pari.allocatemem(10**9)
u=sp.symbols('u')
exec(open('ideal_check.py').read().split("summary=[]")[0])  # reuse helpers & class list
def lattice(gens,Phi):  # Phi low->high monic, Phi[0]=+-1 ; gens laurent dicts
    n=len(Phi)-1; R=Ring(Phi,0)
    cols=[]
    for g in gens:
        e=evalR(R,g)
        for i in range(n):
            cols.append([int(c) for c in e]); e=R.mul(e,R.u())
    Mx=pari.matrix(n,len(cols),[cols[j][i] for i in range(n) for j in range(len(cols))])
    H=pari.mathnf(Mx); return str(H), int(pari.matdet(H)) if int(pari.matrank(H))==n else 0
out=[]
for m,w,st in classes:
    h=imul(Eof(w),W); M=M_poly(h); D=det_poly(M)
    lo=min(D); Phi=[D.get(lo+i,0) for i in range(max(D)-lo+1)]
    if Phi[-1]<0: Phi=[-c for c in Phi]
    if Phi[-1]!=1 or abs(Phi[0])!=1: out.append((m,w,'det M not monic',Phi[-1],Phi[0])); continue
    HM,iM=lattice([M[i][j] for i in (0,1) for j in (0,1)]+[D],Phi)
    P=sp.Poly(toexpr({k-lo:v for k,v in D.items()}),u); c,fl=sp.factor_list(P)
    facs=[(sp.Poly(f,u),e) for f,e in fl if sp.Poly(f,u).as_expr()!=u]
    used=set(); choices=[]; base=sp.Poly(1,u)
    cc=sp.integer_nthroot(abs(int(c)),2)[0]
    for i,(f,e) in enumerate(facs):
        if i in used: continue
        co=lowcoef(f); rf=sp.Poly(sum(v*u**k for k,v in enumerate(co[::-1])),u)
        if sp.div(rf,f)[1].is_zero: base=base*f**(e//2); used.add(i); continue
        j=[k for k,(g,e2) in enumerate(facs) if k not in used and k!=i and sp.div(rf,g)[1].is_zero][0]
        used|={i,j}; choices.append([(f**a)*(facs[j][0]**(e-a)) for a in range(e+1)])
    res=[]
    for ch in itertools.product(*choices):
        x=base*cc
        for z in ch: x=x*z
        xd0={i:int(v) for i,v in enumerate(lowcoef(x)) if v}
        r2=[]
        for par in (0,1):
            k=-(max(xd0)//2); k=k if k%2==par else k-1
            xd={e+k:v for e,v in xd0.items()}; xb=pbar(xd); dif=padd(xb,xd,-1)
            lo2=min(dif); num=sp.Poly(toexpr({e-lo2:v for e,v in dif.items()}),u)
            qq,rr=sp.div(num,sp.Poly(u**2-1,u)); assert rr.is_zero
            yd={i+lo2+1:int(v) for i,v in enumerate(lowcoef(qq)) if v}
            Hx,ix=lattice([xd,xb,yd,D],Phi)
            r2.append((Hx==HM,ix))
        res.append((sp.degree(x),r2))
    fert_possible=any(all(z[0] for z in r2) for _,r2 in res)
    out.append((m,w,st,'|R/I_M|=',iM,res,'half compatible' if fert_possible else 'ALL HALVES REFUTED'))
for o in out: print(o)
