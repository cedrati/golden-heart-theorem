import sys; sys.path.insert(0,'../S2')
from s2lib import d2num
def cf(a,b):
    out=[]
    while b:
        q=a//b; out.append(q); a,b=b,a-q*b
    return out
def fromcf(w):
    p,q,pp,qq=1,0,0,1
    for a in w: p,pp=a*p+pp,p; q,qq=a*q+qq,q
    return p,q
A=[1,1,10,1]; B=[10,1,1,1]
fams={'34':lambda j:[0,1,2,2,1,1,1]+B*j+[10,1,4]+B*j+[7,1,2],
 '7':lambda j:[0,2,1,11,1]+A*(j+1)+[4]+B*j+[10,1,3,2],
 '-841':lambda j:[0,1,2,2,1,7,1]+B*j+[13]+B*(j+1)+[12,1,2,2,1,2]}
for k,f in fams.items():
    print('fam',k)
    for j in range(3):
        Y,n=fromcf(f(j)); a=(Y+28)%n
        print(j,n,Y,'\n  Y:',cf(Y,n),'\n  a:',cf(a,n), '\n  a-n:', cf(a-n if False else (Y+28),n), d2num(n,Y,28)[1]/(6*n*n)/240)
