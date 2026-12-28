import sympy as sp
u=sp.symbols('u')
for p in range(2,41):
    # tau_p * delta * u^(p+2) : u^(2p)(u^4-u^2+1)-u^2
    f=sp.Poly((u**(2*p)*(u**4-u**2+1)-u**2),u); z=sp.symbols('z')
    g=sp.Poly(z**p*(z*z-z+1)-z,z)   # z=u^2=t^{+-1}
    fs=sp.factor_list(g)[1]; n=[q for q,_ in fs if sp.Poly(q.all_coeffs()[::-1],z).monic()!=q.monic() and q.degree()>0 and q.as_expr()!=z]
    print(p,[ (q.degree(),e) for q,e in fs],'facteurs non autoreciproques:',len(n), 'racine double' if any(e>1 for _,e in fs) else '')
