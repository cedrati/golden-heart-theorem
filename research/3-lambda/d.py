from c import *
# 1. translation nulle : X est-elle scalaire ? et quelles classes tordues (s dorés) ?
for m,t in ((2,0),(4,2),(6,2),(7,1),(11,4)):
    for z,x,j,g1,g2 in sorted(seeds(m,t,30),key=lambda q:abs(q[0]))[:3]:
        r=[]
        for uu in CU: A=X(g1,g2,j,uu); r.append(A[0]==A[3] and A[1]==0)
        # quels cusps c=a/n (n<=30) sont transportes par X vers c+t/m ?
        ok=[]
        for n in range(1,31):
            for a in range(n):
                if gcd(a,n)>1: continue
                b=(a*m+t*n)
                if b%m: 
                    from fractions import Fraction
                    f=Fraction(a,n)+Fraction(t,m); 
                else: 
                    from fractions import Fraction
                    f=Fraction(a,n)+Fraction(t,m)
                if f.denominator!=n: continue
                def g(a,n):
                    if n==1: return (a,-1,1,0)
                    d=pow(a,-1,n); return (a,(a*d-1)//n,n,d)
                h,h2=g(a,n),g(f.numerator,n); good=True
                for uu in CU:
                    A=X(g1,g2,j,uu); v=rho(h,uu); w=rho(h2,uu)
                    p=((A[0]*v[0]+A[1]*v[2])%P,(A[2]*v[0]+A[3]*v[2])%P)
                    if (p[0]*w[2]-p[1]*w[0])%P: good=False;break
                if good: ok.append('%d/%d'%(a,n))
        print('m',m,'t',t,'z',z,'scalaire',all(r),'bouts transportes',len(ok),ok[:12])
