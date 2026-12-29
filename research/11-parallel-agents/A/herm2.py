exec(open('/tmp/agents/A/base.py').read())
import sympy as sp
uu=sp.symbols('u')
def S_(d): return sum(sp.Integer(c)*uu**k for k,c in d.items())
for w in [(1,9,11,2,2),(1,4,8,3,5)]:
    E,N,hs=setup(28,w); M=Mq(E); Ms=sp.Matrix([[S_(M[i][j]) for j in (0,1)] for i in (0,1)])
    dl=uu-1/uu; H=sp.Matrix([[1,1/dl],[-1/dl,1]])
    X=sp.simplify(Ms.subs(uu,1/uu).T*H*Ms - Ms.det()*H)
    print(w, sp.factor(X))
    # also check M+I = rho(h)K0: K0 property
    K0=sp.Matrix([[dl,1],[1,-dl]]); print(sp.simplify(K0.subs(uu,1/uu).T*H*K0))
