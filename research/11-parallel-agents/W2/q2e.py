# Q2e : (i) entrelacement des points fixes de X et G (axes secants ou disjoints) ;
# (ii) coeurs (minimum de n le long de l'orbite G^j X G^-j) des familles des jumelles et du temoin ;
# (iii) transport P G P^-1 d'une pompe du temoin par les conjugateurs P (denominateurs).
import sys,math; sys.path.insert(0,'.')
from w2lib import *
from fractions import Fraction as Fr
def fix(A):
    a,b,c,d=A; disc=(a+d)**2-4*det(A); s=math.sqrt(disc)
    return sorted([(a-d+s)/(2*c),(a-d-s)/(2*c)])
def inter(X,G):
    x1,x2=fix(X); g1,g2=fix(G)
    return (x1<g1<x2)!=(x1<g2<x2)
def pw(G,j):
    R=(1,0,0,1)
    for _ in range(abs(j)): R=mul(R,G if j>0 else inv(G))
    return R
def orbit(n,Y,G,J=4):
    X=EnY(n,Y); out=[]
    for j in range(-J,J+1):
        p=pairX(conj(pw(G,j),X))
        if p and p[0]>1 and math.gcd(*p)==1: out.append((j,p[0],p[1],d2nY(*p)//240))
        else: out.append((j,None))
    return out
# familles des jumelles (LV) : niveau 34 en n=36431 ; trouver G par insertion du bloc
import itertools
sys.path.insert(0,'../PU'); from pumpcore import G2of, seq
Vs=[v for v in itertools.product(range(1,13),repeat=4) if (lambda M:M[0]+M[3])(Mw(v))==34]
def neutral_pumps(n,Y):
    u=cf(Y,n); g=gamb(n,Y); r=rofg(g); X=EnY(n,Y); res=set()
    for i in range(len(u)+1):
        for V in Vs:
            G=mul(mul(Mw(u[:i]),Mw(V)),inv(Mw(u[:i])))
            if G2of(G,Fr(r,28)) is None: continue
            vals,_,neg=seq(g,G,4)
            if not neg and len(set(vals))==1: res.add(G)
    return res
TWL=[(36431,None),(628469,None),(14038165,None)]
L=[tuple(map(int,l.split())) for l in open('../S2/small_1-9-11-2-2_100000000000.txt')]
dct={n:(Y,d) for n,Y,d in L}
for n in [36431,628469,14038165]:
    Y=dct[n][0]
    for G in list(neutral_pumps(n,Y))[:2]:
        X=EnY(n,Y); print('jumelles n=%d niveau %d G=%s tau=%d axes secants=%s'%(n,dct[n][1]//240,G,(lambda A:A[0]+A[3])(mul(X,G)),inter(X,G)))
        print('    orbite (j,n,Y,niveau):',[(o[0],o[1],o[3]) if len(o)>2 else o for o in orbit(n,Y,G)])
for (n,Y),G in [((85,24),(38733,-10943,136976,-38699)),((811,438),(121,-47,224,-87))]:
    X=EnY(n,Y); print('temoin n=%d G=%s tau=%d axes secants=%s'%(n,G,(lambda A:A[0]+A[3])(mul(X,G)),inter(X,G)))
    print('    orbite:',[(o[0],o[1],o[3]) if len(o)>2 else o for o in orbit(n,Y,G)])
