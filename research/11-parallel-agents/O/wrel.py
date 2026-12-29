# Relations entre d2(c0), w0 = iota(c0) et la forme quadratique Q_E (Q(f)=det(f,Ef)).  + test iota(E c) vs E iota(c)
import sys,math,pickle,random
from fastd2 import D2
sys.path.insert(0,'../C'); from lib import Eof
from fractions import Fraction as Fr
import numpy as np
w,m=tuple(map(int,sys.argv[1].split())),int(sys.argv[2])
E=Eof(w); d2=D2(E,m)
G=pickle.load(open('gen_%s_1500.pkl'%'-'.join(map(str,w)),'rb'))
ref=[o for o in G['orb'] if o[2]>300][:2]
def nrm(v): return v if v[1]>0 or (v[1]==0 and v[0]>0) else (-v[0],-v[1])
def iota(a,b):
    P=(1+a*b,-a*a,b*b,1-a*b); v0=d2(a,b); pts=[]
    if v0==0: return None
    for _,e,N in ref:
        t=e*b-N*a; x,y=nrm((P[0]*e+P[1]*N,P[2]*e+P[3]*N))
        pts.append((e,N,Fr(d2(x,y)-d2(e,N)-v0*t*t, v0*t)))
    (e1,N1,b1),(e2,N2,b2)=pts; det=e1*N2-e2*N1; X=(b1*N2-b2*N1)/det; Y=(e1*b2-e2*b1)/det
    return (-14*Y,14*X)
def Q(f): return f[0]*(E[2]*f[0]+E[3]*f[1])-f[1]*(E[0]*f[0]+E[1]*f[1])
def act(M,f): return (M[0]*f[0]+M[1]*f[1],M[2]*f[0]+M[3]*f[1])
S=sorted(o for o in G['orb'] if o[0]>0)[:300]; S=S[::5]
rows=[]; comm=0; nadm=[]; nint=[]
for v,a,b in S:
    w0=iota(a,b)
    if w0[0].denominator!=1 or w0[1].denominator!=1: nint.append((v//240,a,b)); continue
    w0=(int(w0[0]),int(w0[1]))
    W=nrm(w0); A_=(E[0]-1,E[1],E[2],E[3]-1); p=A_[0]*W[0]+A_[1]*W[1]; q=A_[2]*W[0]+A_[3]*W[1]
    if not(math.gcd(*W)==1 and p%m==0 and q%m==0 and math.gcd(p,q)==m): nadm.append((a,b,w0,math.gcd(*W),math.gcd(p,q))); continue
    rows.append((d2(a,b),Q((a,b))//m,Q(w0)//m,(Q((a+w0[0],b+w0[1]))-Q((a,b))-Q(w0))//m, d2(*nrm(w0))))
    Ec=nrm(act(E,(a,b))); wE=iota(*Ec); wE=(int(wE[0]),int(wE[1])) if wE[0].denominator==1 and wE[1].denominator==1 else None; Ew=act(E,w0)
    if wE in (Ew,(-Ew[0],-Ew[1])): comm+=1
print('iota(E c) = +-E iota(c) :',comm,'/',len(rows)); print('w0 non entier:',len(nint),nint[:12]); print('w0 non admissible:',len(nadm),nadm[:5])
R=np.array(rows,float)
for name,cols in (('d2 ~ n0,nw,b',[R[:,1],R[:,2],R[:,3]]),('d2(c)+d2(w) ~ n0,nw,b',None)):
    y=R[:,0] if cols else R[:,0]+R[:,4]
    Xm=np.column_stack([R[:,1],R[:,2],R[:,3],np.ones(len(R))]); co,*_=np.linalg.lstsq(Xm,y,rcond=None)
    print(name,np.round(co,5),'resid max',np.abs(Xm@co-y).max(), 'scale', np.abs(y).max())
for r in rows[:8]: print(r)
