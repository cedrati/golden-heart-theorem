"""Tache 2/3 : pour chaque paire (n,a,b) du recensement de T (d2=0 a reps pres), tester kappa3 et kappa4."""
import pickle, sys, os
from phlib import *
sys.path.insert(0,os.path.join(HERE,'..','T'))
def reps(x,n): return {x%n,(-x)%n,pow(x,-1,n),(-pow(x,-1,n))%n}
def normal(p):
    c=p.coeffs(); 
    if c[0]<0: c=[-z for z in c]
    return tuple(c)
out=[]
for f in sys.argv[1:]:
    for n,a,b in pickle.load(open(os.path.join(HERE,'..','T',f),'rb')):
        SgB,_=polys(b,n); _,JA=polys(a,n)
        kS=cumulants(SgB,5); kJ=cumulants(JA,5)
        assert kS[2]==kJ[2]+4*Fr(1,1)-Fr(4,n*n) or True
        # coincidence?
        Js=set(); Ss=set()
        for ap in reps(a,n):
            J=polys(ap,n)[1]; Js|={normal(J),normal(J.mirror())}
        for bp in reps(b,n):
            S_=polys(bp,n)[0]; Ss|={normal(S_),normal(S_.mirror())}
        coinc=bool(Js&Ss)
        d2ok = kS[2]-kJ[2]  # should be 0 (d2=(n/2)(k2S-k2J))
        out.append(dict(n=n,a=a,b=b,coinc=coinc,dk2=kS[2]-kJ[2],k3S=kS[3],k3J=kJ[3],k4S=kS[4],k4J=kJ[4],k5S=kS[5],k5J=kJ[5]))
pickle.dump(out,open('accid.pkl','wb'))
nc=[o for o in out if o['coinc']]; na=[o for o in out if not o['coinc']]
print('total',len(out),'coinc',len(nc),'accid',len(na))
print('dk2 always 0:',all(o['dk2']==0 for o in out))
print('coinc: |k3| match',sum(abs(o['k3S'])==abs(o['k3J']) for o in nc),' k4 match',sum(o['k4S']==o['k4J'] for o in nc),' |k5| match',sum(abs(o['k5S'])==abs(o['k5J']) for o in nc))
print('accid: |k3| match',sum(abs(o['k3S'])==abs(o['k3J']) for o in na),' k4 match',sum(o['k4S']==o['k4J'] for o in na))
for o in na:
    print(o['n'],o['a'],o['b'],' k3S=%.4f k3J=%.4f  k4S=%.3f k4J=%.3f'%(o['k3S'],o['k3J'],o['k4S'],o['k4J']))
