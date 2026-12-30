# Q2b : paires (X,G), G = M_V (V rotation d'un cycle primitif de trace 34), X de trace -784, det -1, tr(XG) = tau.
# Classe de X = periode (a rotation pres) du point fixe attractif. Jumelles / miroir / temoin / autre.
import sys,math,subprocess,itertools,collections; sys.path.insert(0,'.')
from w2lib import *
D=614660; sD=math.isqrt(D)
def period(P,Q):
    # cf de (P+sqrt D)/Q, Q | D-P^2
    if (D-P*P)%Q: P*=abs(Q); Q*=abs(Q); raise ValueError
    seen={}; out=[]
    while (P,Q) not in seen:
        seen[(P,Q)]=len(out)
        a=(P+sD)//Q if Q>0 else (P+sD+1)//Q
        # floor((P+sqrt D)/Q) exactement
        a=math.floor((P+math.sqrt(D))/Q)
        # correction exacte
        while not (a*Q<=P+sD if Q>0 else a*Q>=P+sD+1): a-=1
        out.append(a); P=a*Q-P; Q=(D-P*P)//Q
        if len(out)>5000: return None
    i=seen[(P,Q)]; per=out[i:]
    return min(tuple(per[k:]+per[:k]) for k in range(len(per)))
def clsX(X):
    x,y,z,w=X; return period(-(x-w),-2*z)
REF={}
for name,wd in [('jumelles',TW),('miroir',(1,2,2,11,9)),('temoin',WIT),('temoin-miroir',(6,2,1,2,1,2,1,1,1)),('cousine',(2,2,5,5,5))]:
    REF[clsX(Eof(wd))]=name
print('references',REF)
cyc=set()
for ell,amax in ((2,33),(4,33),(6,12),(8,5)):
    for v in itertools.product(range(1,amax),repeat=ell):
        M=Mw(v)
        if M[0]+M[3]==34 and det(M)==1:
            cyc.add(min(tuple(v[k:]+v[:k]) for k in range(ell)))
# primitifs seulement
prim=[c for c in cyc if not any(len(c)%d==0 and c==c[:d]*(len(c)//d) for d in range(1,len(c)))]
print('cycles primitifs trace 34, det 1 :',sorted(prim,key=len))
B=int(sys.argv[1]) if len(sys.argv)>1 else 300000
res=collections.Counter()
for c in sorted(prim,key=len):
    for tau in (44,-44,-26700,-26612):
        G=Mw(c)
        o=subprocess.run(['./q2b',*map(str,G),str(tau),str(B)],capture_output=True,text=True).stdout.split('\n')
        for l in o:
            if not l: continue
            X=tuple(map(int,l.split())); k=clsX(X)
            res[(c,tau,REF.get(k,'autre'))]+=1
for k,v in sorted(res.items()): print(k,v)
