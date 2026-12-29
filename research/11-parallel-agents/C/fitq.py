import sys,pickle,math
import numpy as np
g,allv=pickle.load(open(sys.argv[1],'rb'))
x0=float(sys.argv[2]); wd=float(sys.argv[3])
pts=[(e,N,v//g) for v,e,N,cp in allv if abs(e/N-x0)<wd and N>30]
print(len(pts))
X=np.array([[e*e,e*N,N*N,e,N,1] for e,N,v in pts],float); y=np.array([v for e,N,v in pts],float)
for cols in ([0,1,2],[0,1,2,3,4,5]):
    co,res,rk,sv=np.linalg.lstsq(X[:,cols],y,rcond=None)
    r=y-X[:,cols]@co
    print(cols,np.round(co,4),'max resid',np.abs(r).max())
# sign-flip-free: use |v|
