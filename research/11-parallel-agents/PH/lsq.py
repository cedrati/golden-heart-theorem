import sys, pickle, numpy as np, itertools
from fractions import Fraction as Fr
J=int(sys.argv[1]); which=sys.argv[2]; spec=sys.argv[3]
rows,ys,info=pickle.load(open('raw_%d_%s.pkl'%(J,which),'rb'))
# spec: comma list of name^p, name in S11,S13,S31,S22,S23,S32,S14,S41,S33,S24,S42,S15,S51,1 ; products with *
def val(term,r,c):
    v=Fr(1)
    for f in term.split('*'):
        nm,p=f.split('^'); p=int(p)
        x = Fr(1) if nm=='1' else r[(int(nm[1]),int(nm[2]))]
        v*=x*Fr(c)**p
    return v
terms=spec.split(',')
X=np.array([[float(val(t,r,i[1])) for t in terms] for r,i in zip(rows,info)])
y=np.array([float(v) for v in ys])
sol,res,rk,sv=np.linalg.lstsq(X,y,rcond=None)
print('rank',rk,'/',len(terms),'maxres',np.max(np.abs(X@sol-y)),'max|y|',np.max(np.abs(y)))
for t,s in zip(terms,sol): print(' ',t,s,Fr(s).limit_denominator(2000))
