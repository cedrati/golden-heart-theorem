import sys, pickle, numpy as np
from fractions import Fraction as Fr
J=int(sys.argv[1]); which=sys.argv[2]; spec=sys.argv[3]
rows,ys,info=pickle.load(open('raw_%d_%s.pkl'%(J,which),'rb'))
def val(term,r,a,c):
    d=pow(a,-1,c) if c>1 else 0
    v=Fr(1)
    for f in term.split('*'):
        nm,p=f.split('^'); p=int(p)
        if nm=='1': x=Fr(1)
        elif nm=='a': x=Fr(a)
        elif nm=='d': x=Fr(d)
        else: x=r[(int(nm[1]),int(nm[2]))]
        v*=x**p if nm in 'ad' else x
        if nm not in 'ad': v*=Fr(c)**p
        elif nm in 'ad': pass
    return v
terms=spec.split(',')
cvals=[]
def tv(t,r,i):
    # allow "c^p" factor
    v=Fr(1); a,c=i
    for f in t.split('*'):
        nm,p=f.split('^'); p=int(p)
        if nm=='c': v*=Fr(c)**p
        elif nm=='a': v*=Fr(a)**p
        elif nm=='d': v*=Fr(pow(a,-1,c))**p
        elif nm=='1': pass
        else: v*=r[(int(nm[1]),int(nm[2]))]**p
    return v
X=np.array([[float(tv(t,r,i)) for t in terms] for r,i in zip(rows,info)])
y=np.array([float(v) for v in ys])
sol,res,rk,sv=np.linalg.lstsq(X,y,rcond=None)
print('rank',rk,'/',len(terms),'maxres',np.max(np.abs(X@sol-y)))
for t,s in zip(terms,sol): print(' ',t,round(s,8),Fr(s).limit_denominator(5000))
