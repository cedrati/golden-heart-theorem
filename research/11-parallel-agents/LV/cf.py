import sys,collections
def cf(a,b):
    out=[]
    while b:
        q=a//b; out.append(q); a,b=b,a-q*b
    return out
L=[tuple(map(int,l.split())) for l in open('../S2/small_1-9-11-2-2_100000000000.txt')]
for lev in map(int,sys.argv[1:]):
    S=sorted((n,Y) for n,Y,d in L if d==240*lev)
    print('level',lev)
    for n,Y in S[:12]:
        print('  ',n,Y,cf(Y,n),'|',cf((Y+28)%n,n))
