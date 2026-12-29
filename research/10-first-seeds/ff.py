"""Exact finite-field obstruction.  c' = R c with R = (E-1)/m (det 1, rational).  Gamma_R = SL2Z cap R^-1 SL2Z R.
Pairs (line v_c, line v_{Rc}) mod l = union over cusps c0 of Gamma_R of orbits of H = {(rho(g), rho(R g R^-1)) : g in Gamma_R}."""
import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
import sys,pickle
exec(open(_os.path.join(RES,'10-first-seeds/ideal.py')).read().split("\nif __name__")[0])
from math import gcd
S_=(0,-1,1,0);T_=(1,1,0,1);Ti_=(1,-1,0,1);Si_=(0,1,-1,0)
def adj(A): return (A[3],-A[1],-A[2],A[0])
def gammaR(E,m):
    A=(E[0]-1,E[1],E[2],E[3]-1); m2=m*m
    inG=lambda g: all(x%m2==0 for x in im(im(A,g),adj(A)))
    conj=lambda g: tuple(x//m2 for x in im(im(A,g),adj(A)))
    reps=[(1,0,0,1)]; word={0:[]}; Q_=[0]; table={}
    def find(g):
        gi=iv(g)
        for j,r in enumerate(reps):
            if inG(im(g,iv(r))): return j
        return None
    while Q_:
        i=Q_.pop(0)
        for nm,s in (('S',S_),('T',T_)):
            g=im(reps[i],s); j=find(g)
            if j is None: reps.append(g); j=len(reps)-1; Q_.append(j)
            table[i,nm]=j
            if len(reps)>5000: raise Exception('index trop grand')
    gens=[]
    for (i,nm),j in table.items():
        s=S_ if nm=='S' else T_
        g=im(im(reps[i],s),iv(reps[j]))
        if g!=(1,0,0,1) and g!=(-1,0,0,-1): gens.append(g)
    gens.append((-1,0,0,-1))
    return reps,gens,conj
def rhomod(M,u,l):
    ui=pow(u,l-2,l); di=pow((u-ui)%l,l-2,l)
    def Tk(k): a,b=pow(u,k%(l-1),l),pow(ui,k%(l-1),l); return (a,(a-b)*di%l,0,b)
    mm_=lambda A,B:((A[0]*B[0]+A[1]*B[2])%l,(A[0]*B[1]+A[1]*B[3])%l,(A[2]*B[0]+A[3]*B[2])%l,(A[2]*B[1]+A[3]*B[3])%l)
    R=(1,0,0,1); M=tuple(M)
    while M[2]:
        q=M[0]//M[2]; R=mm_(mm_(R,Tk(q)),(0,l-1,1,0)); M=im((0,1,-1,0),im((1,-q,0,1),M))
    if M[0]<0: R=tuple(-x%l for x in R); M=tuple(-x for x in M)
    return mm_(R,Tk(M[1]))
def line(v,l):
    a,b=v[0]%l,v[1]%l
    if b: ib=pow(b,l-2,l); return (a*ib%l,1)
    return (1,0) if a else None
def act(A,L,l):
    return line((A[0]*L[0]+A[1]*L[1],A[2]*L[0]+A[3]*L[1]),l)
def Mmod(E,u,l):
    M=Mq(E); ui=pow(u,l-2,l)
    ev=lambda d: sum(v*(pow(u,k,l) if k>=0 else pow(ui,-k,l)) for k,v in d.items())%l
    return tuple(ev(M[i][j]) for i in (0,1) for j in (0,1))
def test(E,m,l,u,G=None):
    reps,gens,conj=G or gammaR(E,m)
    H=[(rhomod(g,u,l),rhomod(conj(g),u,l)) for g in gens]
    Rm=(E[0]-1,E[1],E[2],E[3]-1)
    starts=set()
    for r in reps:
        c=(r[0],r[2]); p=(Rm[0]*c[0]+Rm[1]*c[1]); q=(Rm[2]*c[0]+Rm[3]*c[1]); g_=gcd(p,q); p//=g_; q//=g_
        # k with k e1 = (p,q)
        if q==0: k=(p,0,0,p)
        else:
            if q<0: p,q=-p,-q
            y=pow(p%q,-1,q) if q>1 else 0; k=(p,(p*y-1)//q,q,y) if q>1 else (p,p-1,1,1) if False else (p,-1,1,0) if q==1 else None
        L1=line((rhomod(r,u,l)[0],rhomod(r,u,l)[2]),l); L2=line((rhomod(k,u,l)[0],rhomod(k,u,l)[2]),l)
        starts.add((L1,L2))
    seen=set(starts); Q_=list(starts)
    while Q_:
        a,b=Q_.pop()
        for A,B in H:
            n=(act(A,a,l),act(B,b,l))
            if n not in seen: seen.add(n); Q_.append(n)
    Mm=Mmod(E,u,l)
    ok=False
    for a,b in seen:
        x=(Mm[0]*a[0]+Mm[1]*a[1])%l; y=(Mm[2]*a[0]+Mm[3]*a[1])%l
        if (x*b[1]-y*b[0])%l==0: ok=True; break
    return ok,len(seen),len(reps)
if __name__=='__main__':
    L=[x.rstrip('\n').split('\t') for x in open(_os.path.join(RES,'10-first-seeds/classes.tsv')) if not x.startswith('#')][1:]
    cls=[(int(m),tuple(map(int,w.split())),s) for m,w,s,_ in L if s in ('OPEN','GIVES')]
    sel=[c for c in cls if c[2]=='OPEN']+[c for c in cls if c[2]=='GIVES' and c[0]>=24]
    for m,w,s in sel:
        E=Eof(w); G=gammaR(E,m); res=[]
        for l in (5,7,11,13,17,19,23,29,31,37,41,43):
            for u in range(2,l-1):
                if (u*u)%l in (1,) : continue
                d=(u-pow(u,l-2,l))%l
                if d==0 or (d*d+1)%l==0: continue
                ok,n,mu=test(E,m,l,u,G)
                if not ok: res.append((l,u))
        print(s,m,w,'indice',len(G[0]),'obstructions',res[:6],len(res),flush=True)
