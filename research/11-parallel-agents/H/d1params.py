"""Parametres des sols a distance 1 : c = b + k p (p sommet de la bande, (p,b) arete de bord qui separe c de la bande)."""
import sys,os,pickle; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from farey import *
D=pickle.load(open('census01.pkl','rb'))
def fan(S,p):
    n=0
    for j in range(-2,3):
        for t in S.tris:
            if p in [act(S.pw(j),v) for v in t]: n+=1
    return n
f=open('d1params.txt','w')
allk=[]
for w,R in D.items():
    so=[z for z in R['z'] if z['soil'] and z['dist']==1]
    if not so: continue
    if any(z['soil'] and z['dist']==0 for z in R['z']): continue
    S=Strip(R['E']); ks=[]
    for z in so:
        (P,Q),dP,dQ=z['info']; c=z['c']
        piv,oth=(P,Q) if dP==1 else (Q,P)
        k=abs(det(c,oth)); ks.append((k,fan(S,piv),c,piv,oth))
    ks.sort()
    allk.append((ks[0][0],max(w),w))
    f.write(f"{R['m']}\t{' '.join(map(str,w))}\tmax(w)={max(w)}\tnb_sols_d1(mod E)={len(so)}\tk(min)={ks[0][0]}\tfan(pivot)={ks[0][1]}\ttous_k={[x[0] for x in ks]}\tex c={ks[0][2]} pivot={ks[0][3]} b={ks[0][4]}\n")
print(sorted(allk))
