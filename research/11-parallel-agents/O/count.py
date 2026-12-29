# (a) comptage des orbites dedupliquees (representant canonique) par niveau |d2|, en fonction de la hauteur X
import pickle, numpy as np, math
from collections import Counter
D=[pickle.load(open('scan_10000_%d.pkl'%w,'rb')) for w in (0,2)]
small=sorted(sum((d['small'] for d in D),[]))
h=np.concatenate([d['h'] for d in D]); ab=np.concatenate([d['absd2'] for d in D]); Nn=np.concatenate([d['N'] for d in D])
print('orbites (representants canoniques, h=max(|e|,N)<=10000):',len(h))
print('plus petits niveaux |d2|/240 (niveau, nb orbites):',sorted(Counter(a//240 for a,*_ in small).items())[:15])
print('min |d2| = %d ; zeros : %d'%(ab.min(), (ab==0).sum()))
reps={}
for lev in (7,20,34):
    pts=sorted([(max(abs(e),N),e,N,Qn) for a,v,e,N,Qn in small if a==240*lev])
    print('\n|d2|=%d : %d orbites. representants (h, e/N, n=Q/m):'%(240*lev,len(pts)))
    print('  ',', '.join('%d/%d'%(e,N) for _,e,N,_ in pts))
    print('   n :',[q for *_,q in pts])
    for X in (1000,2000,3000,5000,7500,10000):
        k=sum(1 for p in pts if p[0]<=X); tot=(h<=X).sum()
        print('   X=%5d : %3d orbites (total orbites %8d, ratio k/X=%.4f, k/log X=%.2f)'%(X,k,tot,k/X,k/math.log(X)))
# repartition de |d2|/h^2
for X0,X1 in ((1,1000),(1000,3000),(3000,6000),(6000,10001)):
    s=(h>=X0)&(h<X1); print('h in [%d,%d): min |d2|/h = %.3f, min |d2|/h^2 = %.2e, mediane |d2|/h^2 = %.1f'%(X0,X1,(ab[s]/h[s]).min(),(ab[s]/h[s]**2).min(),np.median(ab[s]/h[s]**2)))
