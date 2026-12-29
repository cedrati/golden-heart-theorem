# Niveau polynome : D_{P c}(u) vs D_c(u) pour la parabolique P fixant le zero c0 (classes fertiles), sur quelques c.
import sys,math
sys.path.insert(0,'../C'); from lib import Eof,Mof,Dc,L
def run(w,m,c0,cs):
    E=Eof(w); M=Mof(E); a,b=c0; P=(1+a*b,-a*a,b*b,1-a*b)
    D0,_=Dc(E,m,M,a,b); print(w,'c0',c0,'D_c0 nul ?',D0.iszero() if D0 is not None else None)
    for e,N in cs:
        x,y=P[0]*e+P[1]*N,P[2]*e+P[3]*N
        if y<0: x,y=-x,-y
        D1,_=Dc(E,m,M,e,N); D2_,_=Dc(E,m,M,x,y)
        if D1 is None or D2_ is None: print('  non adm',e,N); continue
        c1=D1.coeffs(); c2=D2_.coeffs()
        rel='D_Pc = D_c * u^%d'%(D2_.lo()-D1.lo()) if c1==c2 else ('D_Pc = -D_c * u^k' if c1==[-x for x in c2] else ('miroir' if c1==c2[::-1] or c1==[-x for x in c2[::-1]] else 'autre'))
        print('  c=%d/%d Pc=%d/%d'%(e,N,x,y), rel, 'deg span',D1.hi()-D1.lo(),D2_.hi()-D2_.lo())
import pickle,random
for w,m,c0 in (((2,2,5,5,5),28,(5,2)),((1,3,8,3,6),27,(5,4))):
    G=pickle.load(open('gen_%s_1500.pkl'%'-'.join(map(str,w)),'rb'))
    random.seed(5); cs=[(e,N) for v,e,N in random.sample([o for o in G['orb'] if o[2]<60],5)]
    run(w,m,c0,cs)
