import sympy as sp
x,a,b,c,d=sp.symbols('x a b c d')
g=sp.Matrix(2,2,sp.symbols('g00 g01 g10 g11'))
G=sp.Matrix([[a,b],[c,d]]); S=sp.Matrix([[0,-1],[1,0]])
R=sp.Matrix([[sp.cos(x),-sp.sin(x)],[sp.sin(x),sp.cos(x)]])
rt=G+x**2*g+x**3*sp.Rational(7,6)*(S*G-G*S)
rho=R.T*rt*R
u=sp.exp(x); Dl=u-1/u
Sig=rho[1,0]; J=rho[1,0]-Dl*rho[1,1]
def kap(f,n=3):
    L=sp.series(sp.log(f/c),x,0,n+1).removeO()
    return [sp.factorial(k)*L.coeff(x,k) for k in range(1,n+1)]
for nm,f in (('Sig',Sig),('J',J)):
    ks=kap(sp.expand(sp.series(f,x,0,4).removeO()))
    ks=[sp.factor(sp.expand(k).subs(b,(a*d-1)/c)) for k in ks]
    print(nm); [print('  k%d ='%(i+1),k) for i,k in enumerate(ks)]
