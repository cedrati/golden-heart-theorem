import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
# Pour chaque classe E du recensement (s<3000) ayant >=2 coincidences (a miroir pres) : graine = membre minimal (g=g'=1),
# ensemble admissible (pointes N<=NM), coincidences engendrees (s<3000) vs membres de la classe.
import sys,pickle
sys.path.insert(0,_os.path.join(RES,'3-lambda')); sys.path.insert(1,_os.path.join(RES,'1-slope-and-core'))
from math import gcd,isqrt
from fractions import Fraction as Fr
from collections import defaultdict,Counter
import c as C59
from cls import cyc,E_of,mul
from slope import eq
P=C59.P; CU=C59.CU; rho=C59.rho
inv=lambda M:(M[3],-M[1],-M[2],M[0]); W=(0,1,1,0); S=(0,-1,1,0); T=(1,1,0,1); Ti=(1,-1,0,1); Si=(0,1,-1,0)
def ecls(E): r=cyc(E); return (E[0]+E[3],)+tuple(r)
def gof(e,N):
    if N==0: return (1,0,0,1)
    if N<0: e,N=-e,-N
    d=pow(e%N,-1,N) if N>1 else 0; b=(e*d-1)//N; return (e,b,N,d)
def gam(a,s): a%=s; d=pow(a,-1,s); return (a,(a*d-1)//s,s,d)
def key(s,a,b): 
    o=lambda x:min(x%s,s-x%s,pow(x,-1,s),s-pow(x,-1,s)); return (s,o(a),o(b))
def run(row,members,NM,SM=3000):
    s0,a0,b0=row
    g1=mul(mul(gam(a0,s0),Ti),Si); g2=gam(b0,s0)
    X1=tuple(p-q for p,q in zip(mul(g1,W),g2))
    if X1[2]!=0 or X1[0]!=X1[3]: return None,('X(1) non triangulaire',X1)
    mm,t=X1[0],X1[1]
    Xs=[C59.X(g1,g2,0,uu) for uu in CU]
    for Xm in Xs:
        assert Xm[2]==0 or True
    adm=[(1,0)]
    for N in range(1,NM+1):
        for e in range(N):
            if gcd(e,N)>1: continue
            f=Fr(e,N)+Fr(t,mm); ok=True
            for Xm,uu in zip(Xs,CU):
                vv=rho(gof(e,N),uu); ww=rho(gof(f.numerator,f.denominator),uu)
                p0=(Xm[0]*vv[0]+Xm[1]*vv[2])%P; p1=(Xm[2]*vv[0]+Xm[3]*vv[2])%P
                if (p0*ww[2]-p1*ww[0])%P: ok=False;break
            if ok: adm.append((e,N))
    got=set()
    for e,N in adm:
        for k in (range(-isqrt(SM)-abs(mm)-5,isqrt(SM)+abs(mm)+6) if N else [0]):
            e2=e+k*N; g=gof(e2,N)
            if N: f=Fr(e2,N)+Fr(t,mm); gp=gof(f.numerator,f.denominator)
            else: gp=(1,0,0,1)
            A=mul(mul(mul(mul(inv(gp),g1),mul(mul(W,g),W)),S),T); B=mul(mul(inv(gp),g2),g)
            s=A[2]
            if s<0: A=tuple(-q for q in A); B=tuple(-q for q in B); s=-s
            if not 3<s<SM or B[2]!=s: continue
            a,b=A[0]%s,B[0]%s
            if gcd(a,s)>1 or gcd(b,s)>1: continue
            if eq(a,b,s) or eq(s-a,s-b,s): got.add(key(s,a,b))
    return len(adm),got
if __name__=='__main__':
    NM=int(sys.argv[1])
    Cn=pickle.load(open(_os.path.join(RES,'0-shared/mech/census3.pkl'),'rb'))
    G=defaultdict(set)
    for (s,_),L in Cn.items():
        for r in L: G[ecls(E_of(r['a'],r['b'],r['s']))].add((r['s'],r['a'],r['b'],bool(r['tor'])))
    st=Counter(); fails=[]
    for k,v in sorted(G.items(),key=lambda kv:min(kv[1])):
        mem={key(s,a,b) for s,a,b,_ in v}
        if len(mem)<2: st['classe a un seul membre (a miroir/inverse pres)']+=1; continue
        tor=next(iter(v))[3]
        s0,a0,b0,_=min(v); na,got=run((s0,a0,b0),mem,NM)
        if na is None: st['X(1) non triangulaire']+=1; fails.append((k,got)); continue
        full=mem<=got
        st[('torique' if tor else 'non torique','engendree' if full else 'partielle')]+=1
        if not full: fails.append((k,len(mem),len(mem&got),sorted(mem-got)[:3]))
        if got-mem: st['extra (hors recensement!)']+=1; fails.append(('EXTRA',k,sorted(got-mem)[:3]))
    print(dict(st)); [print('  ',f) for f in fails[:25]]
