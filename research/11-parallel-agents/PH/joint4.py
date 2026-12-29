from phlib import *
def reps(x,n): return sorted({x%n,(-x)%n,pow(x,-1,n),(-pow(x,-1,n))%n})
for n,a,b in [(1271,526,115),(1315,257,511),(161,34,51)]:
    print('n=%d a=%d b=%d'%(n,a,b))
    for ap in reps(a,n)[:2]:
        kJ=cumulants(polys(ap,n)[1],6)
        for bp in reps(b,n):
            kS=cumulants(polys(bp,n)[0],6)
            print('  a=%d b=%d  D2=%s D3=%s D4=%.6g D5=%.6g D6=%.6g'%(ap,bp,kS[2]-kJ[2],kS[3]-kJ[3],kS[4]-kJ[4],kS[5]-kJ[5],kS[6]-kJ[6]))
