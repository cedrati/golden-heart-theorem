import sys; sys.path.insert(0,'/tmp/agents/D')
exec(open('ideal_red.py').read().split("for m,w,st in classes:")[0])
for m,w,st in classes:
    h=imul(Eof(w),W); M=M_poly(h)
    g=P_(M[0][0])[1]
    for (i,j) in ((0,1),(1,0),(1,1)): g=sp.gcd(g,P_(M[i][j])[1])
    if g.as_expr()!=u**4+1: continue
    Mp=[[divL(M[i][j],F8) for j in (0,1)] for i in (0,1)]
    Dp=det_poly(Mp); c,fl=sp.factor_list(P_(Dp)[1]); f=sp.Poly(fl[0][0],u); fb=sp.Poly(sum(v*u**k for k,v in enumerate(lowcoef(f)[::-1])),u)
    for l in (3,5):
        G=sp.gcd(sp.Poly(f.as_expr(),u,modulus=l),sp.Poly(fb.as_expr(),u,modulus=l))
        G8=sp.gcd(G,sp.Poly(u**4+1,u,modulus=l))
        print(m,w,'mod',l,'gcd(f,fbar)=',G.as_expr(),' common with u^4+1:',G8.as_expr())
