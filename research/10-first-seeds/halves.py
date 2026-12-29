import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
import sys,pickle,itertools
exec(open(_os.path.join(RES,'10-first-seeds/adn.py')).read().split("if __name__")[0])
o=pickle.load(open(_os.path.join(RES,'10-first-seeds/data/out_10.pkl'),'rb'))
rows=[]
for m in range(1,10):
    for k,E in classes(m).items():
        n=norm(F(E))
        if n is not None: rows.append((m,k,E,n,True))
LATE={(24,(1,1,2,3,4,1,5))}
for x in o:
    if x[3] is not None: rows.append((x[0],x[1],x[2],x[3],x[4] is not None or (x[0],x[1][2]) in LATE))
def info(m,E):
    f=F(E); lo=min(f); p=sp.Poly({(k-lo,):v for k,v in f.items()},u); c,L=sp.factor_list(p)
    L=[(q,e) for q,e in L if q.as_expr()!=u]
    pairs=[];selfm=[];cyc=0
    seen=set()
    for q,e in L:
        co=tuple(q.all_coeffs()); r=co[::-1]; r=r if r[0]>0 else tuple(-t for t in r)
        iscyc=sp.Poly(q,u).is_cyclotomic
        if r==co: selfm.append((co,e,iscyc))
        elif r not in seen: seen.add(co); pairs.append((co,e,iscyc))
    # number of halves x (up to unit/sign): for pair with exponent e: choose split i in 0..e -> e+1 choices
    nh=1
    for co,e,_ in pairs: nh*=e+1
    return dict(nh=nh,npairs=len(pairs),nself=len(selfm),cyc=sum(1 for z in pairs+selfm if z[2]),deg=max(f)-min(f),c=int(c),pairs=pairs,selfm=selfm)
G=[];Bd=[]
for m,k,E,n,g in rows:
    I=info(m,E); (G if g else Bd).append((m,k[2],I))
from collections import Counter
for nm,S in (('germent',G),('21',Bd)):
    print(nm,len(S),'moities',Counter(i['nh'] for _,_,i in S),'paires',Counter(i['npairs'] for _,_,i in S),'facteurs miroirs',Counter(i['nself'] for _,_,i in S),'cyclo',Counter(i['cyc'] for _,_,i in S),'contenu',Counter(i['c'] for _,_,i in S))
for m,w,i in Bd: print(m,w,'moities',i['nh'],[ (len(c)-1,e,cy) for c,e,cy in i['pairs']],'miroirs',[(len(c)-1,e,cy) for c,e,cy in i['selfm']])
print('--- germent, meme m que les 21')
for m,w,i in G:
    if m in (12,15,18,20,21,22,24): print(m,w,'moities',i['nh'],[ (len(c)-1,e,cy) for c,e,cy in i['pairs']],'miroirs',[(len(c)-1,e,cy) for c,e,cy in i['selfm']])
pickle.dump((G,Bd),open(_os.path.join(RES,'10-first-seeds/data/halves.pkl'),'wb'))
