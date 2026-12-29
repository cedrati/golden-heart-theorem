import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
exec(open(_os.path.join(RES,'10-first-seeds/ideal.py')).read().split("\nif __name__")[0])
from cypari import pari
pari.allocatemem(2*10**9)
def toq(d,s): # laurent dict in u times u^s -> dict in q
    assert all((k+s)%2==0 for k in d); return {(k+s)//2:v for k,v in d.items()}
def pol(d,n,F):  # laurent in q -> vector mod F (monic, F(0)=+-1), F list low->high
    # shift: multiply by q^k is a unit so allow normalising by unit
    lo=min(d) if d else 0; p=[0]*(max(d)-lo+1) if d else [0]
    for k,v in d.items(): p[k-lo]+=v
    return red(p,F)
def red(p,F):
    p=list(p); n=len(F)-1
    while len(p)>n:
        t=p.pop()*F[-1]
        if t:
            L=len(p)
            for i in range(n): p[L-n+i]-=t*F[i]
    return p+[0]*(n-len(p))
def mulq(p,F): return red([0]+p,F)
def hnf(gens,F):
    n=len(F)-1; C=[]
    for g in gens:
        for _ in range(n): C.append(g); g=mulq(g,F)
    if not C: return None
    return pari.mathnf(pari.matrix(len(C),n,[v for c in C for v in c]).mattranspose())
def hstr(H): return str(H)
def low(co): return list(co)[::-1]
def study(m,w,I,verbose=False):
    M=Mq(Eof(w)); N=[[toq(M[0][0],0),toq(M[0][1],1)],[toq(M[1][0],-1),toq(M[1][1],0)]]
    res=[]
    for x in halves(I):
        lx=low(x)
        if any(v for i,v in enumerate(lx) if i%2): res.append(('impair',)); continue
        y=lx[::2]; n=len(y)-1
        if n==0: res.append(('ideal ok','x constant')); continue
        if y[-1]<0: y=[-t for t in y]
        if abs(y[0])!=1 or y[-1]!=1: res.append(('non monique',)); continue
        yb=y[::-1]; yb=[t*yb[-1] for t in yb]
        FF=[0]*(2*n+1)
        for i,a in enumerate(y):
            for j,b in enumerate(yb): FF[i+j]+=a*b
        HM=hnf([pol(N[i][j],2*n,FF) for i in (0,1) for j in (0,1)],FF)
        # omega = (x - xbar)/delta : centred x, x = u^-n * poly(u^2)... need x(1)=+-m, centred with true exponents unknown: try all shifts
        okA=[]; IX=[]
        idxM=int(pari.matdet(HM)) if int(pari.matrank(HM))==2*n else 0
        for sh in range(-n,1):
            xd={2*(i+sh):v for i,v in enumerate(y) if v}; xb={-k:v for k,v in xd.items()}
            dif=Q.pa(xd,xb,-1)
            # divide by u-1/u
            om={}; r=dict(dif)
            while r:
                k=max(r); c=r[k]; om[k-1]=c; r=Q.pa(r,{k:c,k-2:-c},-1)
                if k<-4*n-8: raise ValueError
            H=hnf([pol(toq(xd,0),2*n,FF),pol(toq(xb,0),2*n,FF),pol(toq(om,1),2*n,FF)] if om else [pol(toq(xd,0),2*n,FF),pol(toq(xb,0),2*n,FF)],FF)
            IX.append(int(pari.matdet(H)) if int(pari.matrank(H))==2*n else 0)
            if hstr(H)==hstr(HM): okA.append(sh)
        # kernel of N mod y
        def mat(d):
            # true multiplication matrix by laurent d mod y (inverse of q via y(0)=+-1)
            col=[]; 
            for i in range(n):
                v=[0]*n
                for k,c in d.items():
                    e=[0]*n; e[i]=1
                    for _ in range(abs(k)):
                        if k>0: e=mulq(e,y)
                        else: # q^-1
                            t=e[0]*y[0]; e=[e[j+1]-t*y[j+1] for j in range(n-1)]+[-t*y[n]]
                    v=[a+c*b for a,b in zip(v,e)]
                col.append(v)
            return col
        B=[[mat(N[i][j]) for j in (0,1)] for i in (0,1)]
        rowsM=[]
        for i in (0,1):
            for r in range(n): rowsM+= [B[i][0][c][r] for c in range(n)]+[B[i][1][c][r] for c in range(n)]
        K=pari.matkerint(pari.matrix(2*n,2*n,rowsM)); kc=int(pari.matsize(K)[1])
        vec=[[int(K[r,c]) for r in range(2*n)] for c in range(kc)]
        HB=hnf([v[:n] for v in vec if any(v[:n])]+[v[n:] for v in vec if any(v[n:])],y); unim=int(pari.matdet(HB))
        cl='?'
        P=pari('Pol')(pari(y[::-1]),'q'); irr=int(pari.polisirreducible(P))
        if irr and kc==n and any(any(v[:n]) for v in vec):
            bnf=pari.bnfinit(P,1); J=None
            els=[pari('Pol')(pari(v[:n][::-1]),'q') for v in vec if any(v[:n])]
            J=pari.idealhnf(bnf,els[0])
            for e in els[1:]: J=pari.idealadd(bnf,J,pari.idealhnf(bnf,e))
            cl=(str(bnf.bnf_get_cyc()) if hasattr(bnf,'bnf_get_cyc') else str(pari('b->b.cyc')(bnf)),str(pari.bnfisprincipal(bnf,J,0)),'idx',str(pari('b->b.index')(bnf)))
        res.append((n,'|R/IM|',idxM,'|R/Ix|',sorted(set(IX)),'ideal ok' if okA else 'IDEAL NON',okA,'ker',kc,'unim' if unim==1 else 'NON UNIM %d'%unim,cl))
    return res
if __name__=='__main__':
    for m,w,I in Bd: print('21',m,w,*study(m,w,I),sep='\n     ',flush=True)
    print('=========')
    for m,w,I in sorted(G,key=lambda z:z[0]):
        if m<=24: 
            try: print('G',m,w,*study(m,w,I),flush=True)
            except Exception as e: print('G',m,w,'err',e)
