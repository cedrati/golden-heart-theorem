# Application c0 -> w0 definie par beta(c;c0) = det(f, w0)/14 (loi parabolique). Proprietes de w0.
import sys,math,pickle,random
from fastd2 import D2
sys.path.insert(0,'../C'); from lib import Eof
from fractions import Fraction as Fr
w,m=tuple(map(int,sys.argv[1].split())),int(sys.argv[2])
E=Eof(w); d2=D2(E,m); A=(E[0]-1,E[1],E[2],E[3]-1)
def adm(e,N):
    if N<0: e,N=-e,-N
    p=A[0]*e+A[1]*N; q=A[2]*e+A[3]*N
    return N>0 and math.gcd(e,N)==1 and p%m==0 and q%m==0 and math.gcd(p,q)==m
probe=[(1,1),(0,1)]
def wof(a,b):
    P=(1+a*b,-a*a,b*b,1-a*b); v0=d2(a,b); res=[]
    pts=[]
    e=1
    # deux points tests quelconques (pas besoin d'admissibilite pour la loi ? on prend des admissibles)
    G=wof.G
    for _,e,N in G[:2]:
        t=e*b-N*a; x,y=P[0]*e+P[1]*N,P[2]*e+P[3]*N
        if y<0: x,y=-x,-y
        r=d2(x,y)-d2(e,N); bt=Fr(r-v0*t*t, v0*t); pts.append((e,N,bt))
    (e1,N1,b1),(e2,N2,b2)=pts; det=e1*N2-e2*N1; X=(b1*N2-b2*N1)/det; Y=(e1*b2-e2*b1)/det
    # beta = X e + Y N = det(f,w)/14 = (e*w1 - N*w0)/14  -> w1=14X, w0=-14Y
    return (-14*Y,14*X)
G=pickle.load(open('gen_%s_1500.pkl'%'-'.join(map(str,w)),'rb'))
wof.G=[o for o in G['orb'] if o[2]>300][:2]
small=sorted(o for o in G['orb'] if o[0]>0)[:int(sys.argv[3]) if len(sys.argv)>3 else 25]
for v,a,b in small:
    w0=wof(a,b)
    if w0[0].denominator!=1 or w0[1].denominator!=1: print(a,b,'w0 non entier',w0); continue
    w0=(int(w0[0]),int(w0[1])); 
    ww=wof(*((w0[0],w0[1]) if w0[1]>0 else (-w0[0],-w0[1])))
    print('c0=%d/%d |d2|/240=%d  w0=%s det(f0,w0)=%d  w0 adm=%s |d2(w0)|/240=%s  w(w0)=%s'%(a,b,v//240,w0,a*w0[1]-b*w0[0],adm(*w0),abs(d2(*((w0[0],w0[1]) if w0[1]>0 else (-w0[0],-w0[1]))))//240 if adm(*w0) else '-', ww))
