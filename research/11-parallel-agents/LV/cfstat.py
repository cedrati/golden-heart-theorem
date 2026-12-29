import sys,collections
def cf(a,b):
    out=[]
    while b:
        q=a//b; out.append(q); a,b=b,a-q*b
    return out
L=[tuple(map(int,l.split()[:3])) for l in open(sys.argv[1])]
c=collections.Counter()
for n,Y,d in L:
    u=cf(Y,n); v=cf((Y+28)%n,n)
    c[(abs(d)//240<2000, max(u[1:]+[0]) )]+=1
print(sorted(c.items()))
