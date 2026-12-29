import sympy as sp
u=sp.symbols('u'); a,b,c,d=sp.symbols('a b c d')
S=sp.Matrix([[0,-1],[1,0]]); T=sp.Matrix([[u,1],[0,1/u]])
H=sp.Matrix([[a,b],[c,d]])
sig=lambda X: X.subs(u,1/u)
eqs=list(sig(S).T*H*S-H)+list(sig(T).T*H*T-H)
sol=sp.solve([sp.simplify(e) for e in eqs],[a,b,c,d],dict=True); print(sol)
# also bilinear (no sigma)
eqs2=list(S.T*H*S-H)+list(T.T*H*T-H); print(sp.solve([sp.simplify(e) for e in eqs2],[a,b,c,d],dict=True))
