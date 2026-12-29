"""Agent S2 : S22(x,n) exact en O(log n) via le cocycle F de l'agent P.
F(I)=(0,0); F(Sg)=S F(g) i.e. (F0,F1)->(-F1,F0); F(T^k g): F0+=k F1 + a k^2/2 + c k(k^2+5)/6, F1+= k a + c k^2/2
((a,c) = 1re colonne de g).  Lemme P : F1(g) = 30 c|c| S22(a,c) - 5c/6 + (a^2+d^2)/(2c).
On travaille avec G=2F (entier)."""
from math import gcd
def F2(g):
    """2*F1(g) pour g=(a,b,c,d) dans SL2(Z), exact (entiers)."""
    a,b,c,d=g; qs=[]
    while c!=0:
        q=(2*a+c)//(2*c)   # quotient arrondi : |reste| <= |c|/2, longueur O(log)
        a,b=a-q*c,b-q*d          # T^-q
        a,b,c,d=c,d,-a,-b        # S^-1
        qs.append(q)
    s=a; k=b*s                    # g_end = s*T^k
    G0,G1=s*k*k, s*2*k            # 2F(s T^k) = s*(k^2, 2k)
    A,C=s,0                       # 1re colonne courante
    for q in reversed(qs):
        G0,G1=-G1,G0; A,C=-C,A    # S
        # T^q
        G0,G1=G0+q*G1+A*q*q+C*q*(q*q+5)//3, G1+2*q*A+C*q*q
        A=A+q*C
    return G0,G1
def gam(x,n):
    x%=n; d=pow(x,-1,n); return (x,(x*d-1)//n,n,d)
def Ifast(x,n):
    """I(x)=36 n^4 S22(x,n) = (3n^2*(2F1) + 5n^3 - 3n(a^2+d^2))/5"""
    if n==1: return 1  # S22(0,1)=1/36
    g=gam(x,n); G0,G1=F2(g); a,d=g[0],g[3]
    num=3*n*n*G1+5*n**3-3*n*(a*a+d*d); assert num%5==0
    return num//5
def Iex(x,n):
    return sum((6*j*j-6*j*n+n*n)*(6*((x*j)%n)**2-6*((x*j)%n)*n+n*n) for j in range(n))
def d2num(n,Y,m):
    """retourne (zero?, 6n^2*d2*eps) exact : 6n^2 d2 = 5(I(Y)-I(Y+m)) - 12n^3 + 12n"""
    R=5*(Ifast(Y,n)-Ifast((Y+m)%n,n))-12*n**3+12*n
    return R==0, R
if __name__=='__main__':
    import random
    random.seed(1); bad=0; cnt=0
    for n in list(range(2,120))+[random.randrange(120,2000) for _ in range(150)]:
        for x in range(1,n):
            if gcd(x,n)!=1: continue
            if n>120 and random.random()>0.05: continue
            cnt+=1; bad+= Ifast(x,n)!=Iex(x,n)
    print('Ifast vs Iex : tests',cnt,'echecs',bad)
    # matrice arbitraire (pas seulement celle de gam) : F1 doit verifier le lemme pour tout g
    from fractions import Fraction as Fr
    bad=0
    for _ in range(3000):
        n=random.randrange(2,400); x=random.randrange(-3*n,3*n)
        if gcd(x,n)!=1: continue
        d=pow(x%n,-1,n)+n*random.randrange(-3,4); b=(x*d-1)//n
        if random.random()<0.5: x,b,n,d=-x,-b,-n,-d
        G0,G1=F2((x,b,n,d)); c=abs(n)
        lhs=Fr(G1,2); rhs=Fr(30*n*c*Iex(x%c,c),36*c**4)-Fr(5*n,6)+Fr(x*x+d*d,2*n)
        bad+= lhs!=rhs
    print('lemme P sur g aleatoires (c de signe quelconque) : echecs',bad)
