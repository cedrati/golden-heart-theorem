import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
# Verification independante : (1) flank.py ; (2) enumeration des coincidences par l'ARBRE du theoreme, comparee a hits.pkl
import sys
from math import gcd,sqrt
from cls import mul,E_of,cyc,R
def tree(p,B):
    """toutes les classes mod 1 e/N, N<=B, donnees par [k0;p,j1,-p,k1,p,...,+-p] (k,j non nuls) : (e mod N,N)->(type, mot)"""
    out={}; todo=[(eps,(1,eps*p),(eps*p,)) for eps in (1,-1)]
    while todo:
        eps,(e,N),w=todo.pop()
        if eps==1:
            f=1 if N>0 else -1
            out[((f*e)%(f*N),f*N)]=(1 if w[-1]>0 else -1,w)
        for sg in (1,-1):
            k=sg
            while True:
                e2=e+k*N; N2=N-eps*p*e2
                if abs(N2)>B: break
                todo.append((-eps,(e2,N2),(-eps*p,k)+w)); k+=sg
    return out
def eg(a,b):
    if b==0: return (1 if a>0 else -1,0)
    q=a//b; r=eg(b,a-q*b); return (r[1],r[0]-q*r[1])
def coin(p,e,N):
    b=(e+(p+1)*N,N); a=(N+e,(p-1)*(N+e)+e)
    c=(a[0]-b[0],a[1]-b[1]); g=gcd(*c); assert g==p
    c=(c[0]//p,c[1]//p); x,y=eg(*c); h=(x,y,-c[1],c[0]); assert x*c[0]+y*c[1]==1
    A=(h[0]*a[0]+h[1]*a[1],h[2]*a[0]+h[3]*a[1]);Bb=(h[0]*b[0]+h[1]*b[1],h[2]*b[0]+h[3]*b[1])
    assert A[1]==Bb[1] and A[0]-Bb[0]==p
    return A,Bb
if __name__=='__main__':
    if len(sys.argv)<2:
        txt=open(_os.path.join(RES,'1-slope-and-core/flank.py')).read().split('for p,NM in')[0]
        sys.path.insert(0,_os.path.join(RES,'1-slope-and-core')); ns={}; exec(txt,ns)
        for p,NM in ((3,120),(4,90),(5,130)):
            A=tree(p,NM-1); o=ns['run'](p,NM); bad=good=0
            for g,c,k,L,Rr,m in o:
                Nl,el=L[0],L[1]; Nr,er=Rr[0],Rr[1]
                pred=Nr>1 and (er%Nr,Nr) in A and el*p*Nr==er*p*Nl+(p-2)*Nl*Nr
                bad+=(pred!=g); good+=g
            print('flank p',p,'cas',len(o),'exacts',good,'desaccords avec le theoreme',bad,flush=True)
    H={}
    for s,a,m in R: H.setdefault((m,cyc(E_of(a,a-m,s))[1]),set()).add((s,a))
    tot=0; S=30000
    for p in range(3,10):
        cl=min(((1,p-1,p-1)*2)[i:i+3] for i in range(3)); W=H[(p,cl)]
        E=(1-p-p*p,2-p*p,p,p-1); Z=mul(E,E)
        D=p**4+4; f=sorted(((E[0]-E[3]+sqrt(D))/(2*p),(E[0]-E[3]-sqrt(D))/(2*p))); lo,hi=f
        act=lambda x:(Z[0]*x+Z[1])/(Z[2]*x+Z[3])
        q=lambda x:abs(p*x*x+(E[3]-E[0])*x-E[1])/p      # s = N^2 q(e/N)
        x0=(lo+hi)/2+1e-7; x1=act(x0); y0=hi+(hi-lo)/3+1e-7; y1=act(y0)
        # l'arc exterieur ]y0,y1[ ne contenant pas les points fixes
        inn=lambda x:min(x0,x1)<x<max(x0,x1)
        out=(lambda x:min(y0,y1)<x<max(y0,y1)) if y1>hi else (lambda x:x>y0 or x<y1)
        c=min(q(x0),q(x1),q(y0),q(y1)); B=int(sqrt(S/c))+2; A=tree(p,B)
        pts=[(1,0)]
        for (e,N) in A:
            r=int(sqrt(S))//N+3
            for k in range(int(lo)-r-2,int(hi)+r+2):
                x=(e+k*N)/N
                if inn(x) or out(x): pts.append((e+k*N,N))
        gen=set(); dup=0
        for e,N in pts:
            a,b=coin(p,e,N); s=a[1]
            if not 3<abs(s)<S: continue
            t=(s,a[0]%abs(s)); dup+=t in gen; gen.add(t)
        pos={t for t in gen if t[0]>0}; neg={t for t in gen if t[0]<0}
        ext=pos-W; ex2={(s,a) for s,a in ext if a>p and pow(a,-1,s)+pow(a-p,-1,s)==s-p}
        tot+=len(W&pos)
        print('p',p,'Nmax',B,'s>0',len(pos),'s<0',len(neg),'doublons',dup,'hits',len(W),'manquants',len(W-pos),'en trop',len(ext),'(normalises:',len(ex2),')',sorted(ext)[:6],flush=True)
    print('retrouves',tot,'/',len(R))
