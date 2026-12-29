# second-order expansion of rho at u=e^x, conjugated by exp(-xZ), Z=S
import sympy as sp
x=sp.symbols('x')
u=sp.exp(x)
S=sp.Matrix([[0,-1],[1,0]]); T=sp.Matrix([[u,1],[0,1/u]])
R=sp.Matrix([[sp.cos(x),-sp.sin(x)],[sp.sin(x),sp.cos(x)]])  # exp(xZ)
Tt=sp.simplify(R*T*R.inv())
ser=Tt.applyfunc(lambda e: sp.series(e,x,0,3).removeO())
print(ser)
T0=sp.Matrix([[1,1],[0,1]])
g2=ser.applyfunc(lambda e: e.coeff(x,2)); g1=ser.applyfunc(lambda e: e.coeff(x,1))
print('order1',g1,'gamma2(T)',g2,'phi(T)=',g2*T0.inv())
