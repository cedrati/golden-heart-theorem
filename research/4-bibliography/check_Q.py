# Q (BLMH) = (2/x)(V(t)V(1/t)-1)+1, x=-t-1/t : controle sur T(2,n) par la relation d'echeveau de Q ; puis s=943
from sympy import symbols, Matrix, expand, simplify, eye, together
u,x=symbols('u x'); d=u-1/u
T=Matrix([[u,1],[0,1/u]]); S=Matrix([[0,-1],[1,0]]); w=Matrix([1,-d]); ex=lambda M:M.applyfunc(expand)
bar=lambda f:expand(f.subs(u,1/u))
def word(a,s):   # g avec 1re colonne +-(a,s)
    g=eye(2); p,q=a,s
    while q:
        n=-(-p//q); g=ex(g*T**n*S); p,q=q,n*q-p
    return g
def JJ(a,s):
    g=word(a,s); g1=g.subs(u,1); assert abs(g1[0,0])==a and abs(g1[1,0])==s
    J=expand((g*w)[1]); return J,expand(J*bar(J)),expand(g[1,0]*bar(g[1,0]))
# t=-u^-2 -> x = u^2+u^-2
X=u**2+u**-2
q0,q1=2/x-1,1+0*x
for n in range(2,9):
    q0,q1=q1,expand(x*(q1+1)-q0)
    P=JJ(1,n)[1]
    print("T(2,%d)"%n, simplify(q1.subs(x,X)-(2/X*(P-1)+1))==0)
P=JJ(2,5)[1]; print("4_1", simplify((2*x**3+4*x**2-2*x-3).subs(x,X)-(2/X*(P-1)+1))==0)
R={a:JJ(a,943) for a in (173,196,168,332)}
unit=lambda f,g: any(simplify(f/h).is_Mul or simplify(f/h).is_Pow or simplify(f/h).is_number for h in(g,)) 
def coef(f):
    from sympy import Poly
    c=Poly(expand(f*u**200),u).all_coeffs()
    while c and c[-1]==0:c.pop()
    return c
for a,b in((173,196),(168,332)):
    A,B=coef(R[a][0]),coef(R[b][0]); m=lambda c:[-z for z in c]
    same=B in(A,m(A),A[::-1],m(A[::-1]))
    print(a,b,"JJbar egal:",R[a][1]==R[b][1],"SigSigbar egal:",R[a][2]==R[b][2],"Jones egal (unite/miroir):",same)
