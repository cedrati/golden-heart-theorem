from sympy import *
e,mu=symbols('e mu')
h=symbols('h00 h01 h10 h11'); g=symbols('g00 g01 g10 g11'); k=symbols('k00 k01 k10 k11')
H=Matrix([[h[0],h[1]],[h[2],h[3]]]);G=Matrix([[g[0],g[1]],[g[2],g[3]]]);K=Matrix([[k[0],k[1]],[k[2],k[3]]])
Cm=Matrix([[1,e],[-e,1]]);Cp=Matrix([[1,-e],[e,1]])
Kb=Matrix([[2*e,1],[1,-2*e]])
M=Cm*H*Cp*Kb-eye(2)
a=Cm*G*Cp*Matrix([1,0]); b=Cm*K*Cp*Matrix([1,0])
Ma=M*a
D=expand(Ma[0]*b[1]-Ma[1]*b[0])
E=Matrix([[h[1],h[0]],[h[3],h[2]]]);A=E-eye(2)
f=Matrix([g[0],g[2]]);f2=Matrix([g[1],g[3]]);fp=Matrix([k[0],k[2]]);f2p=Matrix([k[1],k[3]])
det2=lambda x,y: x[0]*y[1]-x[1]*y[0]
r1=(h[1]-1)*g[0]+h[0]*g[2]-mu*k[0]; r2=h[3]*g[0]+(h[2]-1)*g[2]-mu*k[2]
G1=det2(A*f2,fp)+det2(A*f,f2p)
rest=expand(D-(k[2]*r1-k[0]*r2)-e*G1)
print(rest.coeff(e,0), rest.coeff(e,1))
R=expand(rest/e**2)
assert expand(R*e**2-rest)==0
print(str(R).replace('**','^'))
a_,b_,c_,d_=A[0,0],A[0,1],A[1,0],A[1,1]
p=(A*f2)[0]; q=(A*f2)[1]
hdg=g[0]*g[3]-g[1]*g[2]-1; hdgp=k[0]*k[3]-k[1]*k[2]-1; hdet=h[0]*h[3]-h[1]*h[2]-1; htr=h[1]+h[2]+mu**2
for s in [(1,1),(1,-1),(-1,1),(-1,-1)]:
  comb=(q+mu*k[3])*r1+(-p-mu*k[1])*r2-(a_*d_-b_*c_)*hdg+mu**2*hdgp+s[0]*hdet+s[1]*htr
  print(s, expand(mu*G1-comb))
