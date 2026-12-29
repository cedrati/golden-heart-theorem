from tlib import *
from sympy import factorint
from collections import Counter
def S22i(a,c):
    from fractions import Fraction as F
    tot=0
    for j in range(c):
        s=(a*j)%c; tot+=(6*j*j-6*j*c+c*c)*(6*s*s-6*s*c+c*c)
    return F(tot,36*c**4)
for w in [(1,9,11,2,2),(1,3,3),(3,3,3)]:
    E,m,M,h=setup(w); t2=E[0]+E[3]-2
    T=triples(w,25); st=Counter()
    for t in T:
        n,a,b=t['n'],t['a'],t['b']
        if n<=2: continue
        qa=(m*a*a+t2*a+m)%n; qb=(m*b*b-t2*b+m)%n
        g=gcd(m,n)
        # local type at each prime power
        loc=[]
        for p,k in factorint(n).items():
            q=p**k
            if gcd(b,q)!=1: loc.append('?');continue
            if (a+b)%q==0: loc.append('-b')
            elif (a*b+1)%q==0: loc.append('-1/b')
            else: loc.append('x')
        glob=( (a+b)%n==0 or (a*b+1)%n==0 or (a-b)%n==0 or (a*b-1)%n==0)
        from fractions import Fraction as F
        d2=t['eps']*(30*n*n*(S22i(b,n)-S22i(a,n))-2*n+F(2,n))
        st[(qa==0,qb==0,g,glob,''.join(sorted(set(loc))), d2==t['eps']*(F(2,n)-2*n), d2==0)]+=1
    print(w,'m',m,'trE-2',t2); 
    for k,v in st.items(): print('  qa0,qb0,gcd(m,n),glob-iso,localtypes,d2trivial,d2=0:',k,v)
