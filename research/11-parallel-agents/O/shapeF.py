# forme de F(x)=d2(e/N)/N^2 pour quelques N fixes : signe, changements de signe, minima de |F|
import math
from fastd2 import D2
E=(-575,-232,-518,-209); m=28; d=D2(E,m); A=(E[0]-1,E[1],E[2],E[3]-1)
def adm(e,N):
    p=A[0]*e+A[1]*N; q=A[2]*e+A[3]*N
    return math.gcd(e,N)==1 and p%m==0 and q%m==0 and math.gcd(p,q)==m
for N in (1999,4001):
    pts=[(e/N,d(e,N)/N**2) for e in range(-3*N,4*N) if adm(e,N)]
    ch=[(round(pts[i][0],4),round(pts[i+1][0],4)) for i in range(len(pts)-1) if pts[i][1]*pts[i+1][1]<0]
    print('N=',N,'npts',len(pts),'sign changes',len(ch)); print(ch[:60])
    s=sorted(pts,key=lambda t:abs(t[1]))[:15]; print('min |F|:',[(round(x,4),round(y,4)) for x,y in s])
    for X0 in (-3,-2,-1,-0.5,0,0.5,1,1.5,2,3):
        near=min(pts,key=lambda t:abs(t[0]-X0)); print('  F(%.2f)~%.1f'%(near[0],near[1]),end='')
    print()
