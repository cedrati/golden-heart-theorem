from fractions import Fraction as Fr
from math import gcd
import random, sympy as sp
def B3(x): return x**3 - Fr(3,2)*x**2 + x/2
def s3hk(h,k):
    return sum(Fr(j,k)*B3(Fr((h*j)%k,k)) for j in range(1,k))
def S3(x):
    x=Fr(x); return s3hk(x.numerator % x.denominator, x.denominator)
def ratnum(g,x):
    a,b,c,d=g; k=Fr(x).denominator
    y=(a*x+b)/(c*x+d)
    return ((c*x+d)**2*S3(y)-S3(x)-Fr(1,40)*c/(k**4*(c*x+d)))*(c*x+d)
random.seed(0)
X=sp.symbols('X')
def gam():
    while True:
        c=random.randint(1,30); d=random.randint(-30,30)
        if gcd(c,d)==1: break
    # a d - b c = 1
    a=pow(d,-1,c) if c>1 else 0
    b=(a*d-1)//c
    return (a,b,c,d)
for _ in range(6):
    g=gam(); a,b,c,d=g
    xs=[Fr(random.randint(-50,50),random.randint(1,40)) for _ in range(12)]
    xs=[x for x in xs if c*x+d!=0]
    pts=[(x,ratnum(g,x)) for x in xs]
    poly=sp.interpolate([(sp.Rational(x.numerator,x.denominator),sp.Rational(v.numerator,v.denominator)) for x,v in pts[:5]],X)
    ok=all(poly.subs(X,sp.Rational(x.numerator,x.denominator))==sp.Rational(v.numerator,v.denominator) for x,v in pts[5:])
    print(g, ok, sp.expand(poly), 's3(d,c)=',s3hk(d%c,c),'s3(a,c)=',s3hk(a%c,c))
