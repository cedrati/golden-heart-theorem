import sys,itertools; sys.path.insert(0,'/tmp/agents/D')
exec(open('ideal_hnf.py').read().split("out=[]")[0])
def P_(d):
    lo=min(d); return sp.Poly(toexpr({k-lo:v for k,v in d.items()}),u)
for m,w,st in classes:
    h=imul(Eof(w),W); M=M_poly(h); D=det_poly(M)
    g=P_(M[0][0])
    for (i,j) in ((0,1),(1,0),(1,1)): g=sp.gcd(g,P_(M[i][j]))
    P=P_(D); c,fl=sp.factor_list(P)
    print(m,w,st,'gcdQ(M_ij)=',sp.factor(g.as_expr()),' det M factors:',[(sp.degree(f),e) for f,e in fl])
