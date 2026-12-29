import pickle,sys
from phlib import *
res=pickle.load(open(sys.argv[1],'rb'))
def normal(p):
    c=p.coeffs(); c=[-z for z in c] if c[0]<0 else c; return tuple(c)
def reps(x,n): return {x%n,(-x)%n,pow(x,-1,n),(-pow(x,-1,n))%n}
seen=set(); tot=0; coinc=0; bad=[]
for n,a,b,k2,k30 in res:
    if not k2: continue
    key=(n,min(reps(a,n)),min(reps(b,n)))
    if key in seen: continue
    seen.add(key); tot+=1
    Js=set();Ss=set()
    for ap in reps(a,n):
        J=polys(ap,n)[1]; Js|={normal(J),normal(J.mirror())}
    for bp in reps(b,n):
        S_=polys(bp,n)[0]; Ss|={normal(S_),normal(S_.mirror())}
    if Js&Ss: coinc+=1
    else: bad.append(key)
print('classes (k2 et |k3| compatibles):',tot,' coincidences:',coinc,' non:',bad)
