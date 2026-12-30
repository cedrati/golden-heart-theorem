# pompes neutres par insertion G1 = M_H M_V M_H^-1 (H prefixe de cf(Y/n)), V mot de longueur paire
# (blocs connus + tous les mots de longueur 2 a<=A2 et de longueur 4 a<=A4), test de G2 entiere (pompe bilaterale),
# neutralite d2(j)=0, j=0..3 (thm C de PU). Puis : classes (sur 44) qui realisent (y,z) par une paire-pompe.
import sys, itertools, collections, math
from mklib import *
sys.path.insert(0,'../PU'); from pumpcore import seq, G2of, rofg
NS=int(sys.argv[1]); A2=int(sys.argv[2]); A4=int(sys.argv[3]); only=sys.argv[4] if len(sys.argv)>4 else None
CL={'temoin':'1-1-1-2-1-2-1-2-6_1000000000','cousin':'2-2-5-5-5_1000000000','14835':'1-4-8-3-5_1000000000','12727':'1-27-27_1000000000'}
if only: CL={only:CL[only]}
reps={}
for c in itertools.product(range(CYC[0]),range(CYC[1])):
    X=X_of_ideal(ideal_in_class(c)); reps[cls(ideal_of_X(X))]=X
Vs=[(a,b) for a in range(1,A2+1) for b in range(1,A2+1)]+list(itertools.product(range(1,A4+1),repeat=4))
Vs+= [(7,1,2,1),(1,2,1,7),(1,1,10,1),(13,4,1,13,4,1),(4,1,1,4,1,1),(3,1,1,8),(1,27),(27,27)]
MV={V:Mw(V) for V in Vs}
pts=collections.OrderedDict()
for name,f in CL.items():
    L=[tuple(map(int,l.split())) for l in open('../S2/small_%s.txt'%f)]
    soils=[(n,Y) for n,Y,dd in L if dd==0][:NS]
    cnt=0; pumpsn=0
    for n,Y in soils:
        u=cf(Y,n); R=Mw(u); D=det(R); gw=(R[0],R[1]*D,R[2],R[3]*D); r=rofg(gw); s=Fr(r,m)
        X=EnY(n,Y)
        for i in range(1,len(u)+1):
            H=Mw(u[:i]); Hi=inv(H)
            for V,M in MV.items():
                G1=mul(mul(H,M),Hi)
                if abs(G1[0]+G1[3])<=2: continue
                # test rapide d'entierete de T^-s G1^-1 T^s : 14 | c , et (a-d) - r' c' = 0 mod 14 (cf. MK)
                if G1[2]%14: continue
                if G2of(G1,s) is None: continue
                pumpsn+=1
                vals,G2,ng=seq(gw,G1,4)
                if ng or len(set(vals))!=1: continue
                y,z=tr(G1),tr(mul(X,G1)); cnt+=1
                pts.setdefault((y,z),set()).add((name,n,Y,V,i))
    print(name,'sols',len(soils),'pompes bilaterales',pumpsn,'neutres',cnt,flush=True)
out=open('soilpoints_ins%s.txt'%('_'+only if only else ''),'w'); st=collections.Counter()
for (y,z),src in pts.items():
    g=gram(x0,y,z); h=abs(g)//196; assert g%196==0
    R=sorted(c for c,X in reps.items() if realise(X,y,z,pump=True))
    Rf=sorted(c for c,X in reps.items() if realise(X,y,z))
    names=sorted(set(s[0] for s in src))
    tw=(8,1) in R or (14,1) in R; twf=(8,1) in Rf or (14,1) in Rf
    st[(tuple(names),'jum_pompe' if tw else '-', 'jum_libre' if twf else '-')]+=1
    print(y,z,'kappa',kappa(x0,y,z),'h',str(pari.factor(h)).replace(' ',''),'classes(pompe)',R,'nb classes(libre)',len(Rf),'jum_libre',twf,'sources',sorted(src)[:2],len(src),file=out,flush=True)
for k,v in st.items(): print(k,v)
