import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
# Recensement s<3000 : pour chaque classe E (graine = membre minimal, g=g'=1), existe-t-il une parabolique P_c (c pointe, N>=1)
# entrelacee EXACTEMENT : X rho(P_c) = rho(P_c') X, c' = c + t/m ?  Si oui la classe contient une famille infinie
# (orbite de la paire de base sous <T, P_c>) : definition non vide de "explique".
import sys,pickle
sys.path.insert(0,_os.path.join(RES,'3-lambda')); sys.path.insert(1,_os.path.join(RES,'1-slope-and-core'))
from math import gcd
from fractions import Fraction as Fr
from collections import defaultdict,Counter
import c as C59
from cls import cyc,E_of,mul
P=C59.P; CU=C59.CU; rho=C59.rho; mm=C59.mm
inv=lambda M:(M[3],-M[1],-M[2],M[0]); W=(0,1,1,0); Ti=(1,-1,0,1); Si=(0,1,-1,0)
def ecls(E): r=cyc(E); return (E[0]+E[3],)+tuple(r)
def gof(e,N):
    if N<0: e,N=-e,-N
    d=pow(e%N,-1,N) if N>1 else 0; b=(e*d-1)//N; return (e,b,N,d)
def gam(a,s): a%=s; d=pow(a,-1,s); return (a,(a*d-1)//s,s,d)
def minv(M): return (M[3],(P-M[1])%P,(P-M[2])%P,M[0])
def par(g,uu):
    R=rho(g,uu); u,ui,di=uu; Tm=(u,1,0,ui); return mm(mm(R,Tm),minv(R))   # det rho = 1
NM=int(sys.argv[1])
Cn=pickle.load(open(_os.path.join(RES,'0-shared/mech/census3.pkl'),'rb'))
G=defaultdict(list)
for (s,_),L in Cn.items():
    for r in L: G[ecls(E_of(r['a'],r['b'],r['s']))].append(r)
res={}; st=Counter(); rows=Counter()
for k,v in G.items():
    r0=min(v,key=lambda r:(r['s'],r['a']))
    g1=mul(mul(gam(r0['a'],r0['s']),Ti),Si); g2=gam(r0['b'],r0['s'])
    X1=tuple(p-q for p,q in zip(mul(g1,W),g2))
    tor=bool(r0['tor'])
    if X1[2]!=0 or X1[0]!=X1[3]: res[k]=None; st[(tor,'X(1) non triangulaire')]+=1; continue
    m,t=X1[0],X1[1]
    Xs=[C59.X(g1,g2,0,uu) for uu in CU]
    found=None
    from math import gcd as G_
    step=abs(m)//G_(abs(m),abs(t)) if t else 1
    for N in range(step,NM*step+1,step):
        for e in range(N):
            if gcd(e,N)>1: continue
            f=Fr(e,N)+Fr(t,m)
            if f.denominator!=N: continue
            ok=True
            for Xm,uu in zip(Xs,CU):
                A=mm(Xm,par(gof(e,N),uu)); B=mm(par(gof(f.numerator,N),uu),Xm)
                if A!=B: ok=False;break
            if ok: found=(e,N); break
        if found: break
    res[k]=found
    st[(tor,'parabolique entrelacee' if found else 'aucune (N<=%d*pas)'%NM)]+=1
    for r in v: rows[(bool(r['tor']),bool(found))]+=1
print('classes E :',len(G)); [print('  ',x,st[x]) for x in sorted(st,key=str)]
print('lignes (torique, dans une classe a famille infinie) :',dict(rows))
# cles du recensement (767) :
kc=Counter()
for key,L in Cn.items():
    kc[(any(r['tor'] for r in L), any(res.get(ecls(E_of(r['a'],r['b'],r['s']))) for r in L))]+=1
print('cles (767) (une ligne torique?, une ligne dans une classe a famille infinie?):',dict(kc))
pickle.dump(res,open('census_inf3.pkl','wb'))
