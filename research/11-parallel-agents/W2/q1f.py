import sys,math
sys.path.insert(0,'.')
from w2lib import *
G1=(38733, -10943, 136976, -38699)
def pw(G,j):
    R=(1,0,0,1)
    for _ in range(abs(j)): R=mul(R,G if j>0 else inv(G))
    return R
X=EnY(85,24)
for j in range(-3,4):
    n,Y=pairX(conj(pw(G1,j),X)); print(j,n,cf(Y,n),'| a:',cf((Y+28)%n,n))
