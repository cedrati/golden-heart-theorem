# Q3b : sols du temoin en espace des c (N<=1500) ; transport f -> P f par les conjugateurs P E_w = E_t P ;
# admissibilite pour les jumelles et niveau de l'image.
import sys,math,collections; sys.path.insert(0,'.')
from w2lib import *
Ew=Eof(WIT); Et=Eof(TW)
def content(v): return math.gcd(*v)
def mv(P,f): return (P[0]*f[0]+P[1]*f[1],P[2]*f[0]+P[3]*f[1])
pts=[]
for N in range(1,1501):
    for e in range(-N,2*N):   # une bande de largeur 3 suffit modulo rien ; on prend ce qui vient
        if adm(Ew,e,N): pts.append((e,N))
print('points admissibles du temoin',len(pts))
lev={}
for f in pts:
    n,Y=c2nY(Ew,f); lev[f]=(abs(n),Y,d2nY(abs(n),Y))
soils=[f for f in pts if lev[f][2]==0]
print('zeros de d2 (N<=1500):',len(soils),' n distincts',sorted(set(lev[f][0] for f in soils))[:10])
print(' exemples',[(f,lev[f][:2]) for f in soils[:8]])
Ps={'det35':(46,7,41,7),'det-74':(10,-1,4,7),'det181':None}
# chercher un P de det +-181 et +-269 dans le reseau
v1,v2=(10,-1,4,7),(-6,-11,-25,21)
for x in range(-40,41):
    for y in range(-40,41):
        P=tuple(x*s+y*t for s,t in zip(v1,v2))
        if abs(det(P)) in (181,269,401) and 'det%d'%abs(det(P)) not in Ps or Ps.get('det%d'%abs(det(P)),1) is None:
            Ps['det%d'%abs(det(P))]=P
for name,P in Ps.items():
    assert mul(P,Ew)==mul(Et,P)
    st=collections.Counter(); levs=collections.Counter(); ex=[]
    for f in pts:
        h=mv(P,f); g=content(h); h=(h[0]//g,h[1]//g)
        if h[1]<0: h=(-h[0],-h[1])
        a=adm(Et,*h) if h[1]!=0 else False
        st[(lev[f][2]==0,a,g)]+=1
        if a and lev[f][2]==0:
            n,Y=c2nY(Et,h); k=d2nY(abs(n),Y)//240; levs[k]+=1
            if len(ex)<5: ex.append((f,h,abs(n),Y,k))
    print(name,P,'det',det(P),' (sol?, adm jumelles?, contenu):',sorted(st.items()))
    print('    niveaux des images des sols:',sorted(levs.items(),key=lambda x:abs(x[0]))[:12]); print('    ex',ex)
