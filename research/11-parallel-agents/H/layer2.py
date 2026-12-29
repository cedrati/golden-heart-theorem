"""Couche 2 exacte, tronquee en parametre : pour chaque arete de bord (P,Q) d'une periode et chaque pivot P,
les sommets de couche 1  x_k = Q + k P (k = 1..K, du cote oppose a la bande) ; pour chacun, la droite de ses
voisins est traitee exactement (lines.line_zeros).  Sortie : tous les zeros de d2 a distance 2 dont un
intermediaire x_k a k <= K, avec test exact D_c = 0."""
import sys,os,pickle,time
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from lines import *
from farey import act
def layer1_vertices(S,K):
    for (P,Q) in S.bound:
        for piv,oth in ((P,Q),(Q,P)):
            sg=None
            for e in (1,-1):
                x=norm(oth[0]+e*piv[0],oth[1]+e*piv[1])
                if S.beyond(x,P,Q): sg=e; break
            assert sg is not None
            for k in range(1,K+1):
                yield piv,oth,k,norm(oth[0]+sg*k*piv[0],oth[1]+sg*k*piv[1])
def layer2(w,K,log=None):
    E=Eof(w); m=mval(E); S=Strip(E); d2=D2safe(E,m); M=Mof(E)
    seen={}; out=[]
    for piv,oth,k,x in layer1_vertices(S,K):
        L=line_zeros(E,m,x,d2,check_adm=False)
        if L['full']: out.append(('FULL',piv,k,x)); continue
        for j,f in L['zeros']:
            c=norm(*f)
            if c in seen:
                seen[c]['k']=min(seen[c]['k'],k); continue
            dd,info=fdist(S,c)
            e_,N_=c
            if N_==0: e_,N_=norm(E[0]*e_+E[1]*N_,E[2]*e_+E[3]*N_)
            D,_=Dc(E,m,M,e_,N_)
            seen[c]=dict(c=c,dist=dd,soil=D.iszero(),k=k,x=x,piv=piv)
    return E,m,S,seen,out
if __name__=='__main__':
    K=int(sys.argv[1]); words=[tuple(map(int,a.split(','))) for a in sys.argv[2:]]
    for w in words:
        t=time.time()
        E,m,S,seen,out=layer2(w,K)
        z=list(seen.values())
        d2s=[x for x in z if x['dist']==2]
        print(m,' '.join(map(str,w)),'K=%d'%K,'zeros:',len(z),'non-sols:',sum(1 for x in z if not x['soil']),
              'dist2 sols:',len([x for x in d2s if x['soil']]),'kmin(dist2):',min([x['k'] for x in d2s if x['soil']],default=None),
              'dist<=1 :',len([x for x in z if x['dist']<=1]),'full',len(out),'t=%.0fs'%(time.time()-t),flush=True)
        for x in sorted(d2s,key=lambda x:x['k'])[:6]:
            print('   ',x,flush=True)
