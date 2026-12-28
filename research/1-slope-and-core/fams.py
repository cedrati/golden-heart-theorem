import sympy as sp, pickle
from slope import eq,gcd
p,x=sp.symbols('p x'); u,X,Y=sp.symbols('u X Y')
d=u-1/u
def T(e):
    e=sp.expand(e); P=sp.Poly(e,p,x); i,j,k=P.coeff_monomial(p),P.coeff_monomial(x),P.coeff_monomial(1)
    v=X**i*Y**j*u**k; return sp.Matrix([[v,(v-1/v)/d],[0,1/v]])
S=sp.Matrix([[0,-1],[1,0]]); Si=-S
def word(c,even):
    L=[S]
    for i,ci in enumerate(c): L+= [T(-sp.sympify(ci)),Si] if i%2==0 else [T(sp.sympify(ci)),S]
    return L+([T(sp.Integer(1))] if even else [])
def app(L,v):
    for M in reversed(L): v=(M*v).applyfunc(sp.factor)
    return v
def test(A,B):
    J=app(word(A,True),sp.Matrix([1,-d])); K=app(word(B,False),sp.Matrix([1,0]))
    r=(J-K/u).applyfunc(sp.factor); return r
def ev(c,**k):
    P,q=1,0
    for t in reversed(c):
        t=int(sp.sympify(t).subs({p:k['p'],x:k.get('x',0)})); P,q=t*P+q,P
    return P,q
F={
'F9':([p-1,p,1,x,p-2-x,1,p-2,p+1],[p-1,p+1,p-2-x,1,x,p-1,p+1]),
'F6':([p-1,p,1,p-1,p,p+1],[p-1,p,p+2,p-1,p+1]),
'F6r':([p+1,p,p-1,1,p,p-1],[p+1,p-1,p+2,p,p-1]),
'F8':([p-1,p+2,p-1,1,p-2,p+1],[p-1,p+1,p+2,p-2,p+1]),
'F8r':([p+1,p-2,1,p-1,p+2,p-1],[p+1,p-2,p+2,p+1,p-1]),
}
if __name__=='__main__':
    for n,(A,B) in F.items():
        o=[]
        for P in range(3,8):
            for z in (range(0,P-1) if n=='F9' else [0]):
                s,a=ev(A,p=P,x=z); t,b=ev(B,p=P,x=z); o.append((s==t and eq(a%s,b%s,s),s,a-b))
        print(n,all(q[0] for q in o),[q[1:] for q in o][:9]); print('   identite:',list(test(A,B)))
