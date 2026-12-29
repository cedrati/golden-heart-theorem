import sys,os
sys.path.insert(0,'../S2')
from s2lib import d2num
from s2classes import key_nY
from fractions import Fraction
def fromcf(w):
    p,q,pp,qq=1,0,0,1   # convergents
    for a in w: p,pp=a*p+pp,p; q,qq=a*q+qq,q
    return p,q   # value p/q
TW=key_nY(28,36431,25641); print('twin key',TW)
def check(w):
    Y,n=fromcf(w)
    ok=(28*Y*Y+786*Y+28)%n==0
    key=key_nY(28,n,Y) if ok else None
    z,R=d2num(n,Y,28)
    return n,Y,ok,key==TW,R//(6*n*n)/240 if R%(6*n*n)==0 else R/(6*n*n)/240
H=[0,1,2,2,1,1,1]; X=[10,1,1,1]; C=[10,1,4]; T=[7,1,2]
for j in range(0,8):
    print(j,check(H+X*j+C+X*j+T))
print('level 7 family')
H=[0,2,1,11,1]; A=[1,1,10,1]; B=[10,1,1,1]; T=[10,1,3,2]
for j in range(0,6): print(j,check(H+A*(j+1)+[4]+B*j+T))
print('level -841 family (head 0,1,2,2,1,7,1 ...)')
# 14038165: [0,1,2,2,1,7,1,13,10,1,1,1,12,1,2,2,1,2]; 16256828869: [0,1,2,2,1,7,1,10,1,1,1,13,10,1,1,1,10,1,1,1,12,1,2,2,1,2]
for j in range(0,5): print(j,check([0,1,2,2,1,7,1]+[10,1,1,1]*j+[13]+[10,1,1,1]*(j+1)+[12,1,2,2,1,2]))
