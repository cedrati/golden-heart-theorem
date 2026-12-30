from sympy import Matrix, eye, diag, symbols, solve, linsolve, nsimplify
def M(w):
    R=eye(2)
    for a in w: R=R*Matrix([[a,1],[1,0]])
    return R
def fromcf(w):
    R=M(w); return R[0,0],R[1,0]
m=28;t=-m*m-2
def EnY(n,Y):
    R=m*Y*Y-t*Y+m; assert R%n==0
    return Matrix([[t+1-m*Y,R//n],[-m*n,m*Y+1]])
B=[10,1,1,1]
f=lambda j:[0,1,2,2,1,1,1]+B*j+[10,1,4]+B*j+[7,1,2]
H=[0,1,2,2,1,1,1]
Es=[]
for j in range(4):
    Y,n=fromcf(f(j)); Es.append(EnY(n,Y))
a,b,c,d=symbols('a b c d')
K=Matrix([[a,b],[c,d]])
for j in range(3):
    sol=linsolve(list(K*Es[j]-Es[j+1]*K),[a,b,c,d]); print(sol)
G1=M(H)*M(B)*M(H).inv()
print('G1',G1.tolist())
for j in range(3): print((G1*Es[j]*G1.inv()-Es[j+1]).tolist())
