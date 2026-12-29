import sys,ast
exec("\n".join(open("/tmp/agents/S/halfx.py").read().split("\nif __name__")[0].split("\n")[1:]))
exec(open('/tmp/agents/S/lam.py').read().split("\nif __name__")[0])
idx=[l.rstrip('\n').split('\t') for l in open('/tmp/agents/S/idx.txt')]
def topoly(d):
    lo=min(d) if d else 0
    return sp.Poly(sum(v*U**(k-lo) for k,v in d.items()),U) if d else sp.Poly(0,U)
i=int(sys.argv[1]); E=ast.literal_eval(idx[i][4]); m=int(idx[i][1])
c,hs=halves_of(E); M=Mof(E)
gs=[tuple(map(int,s.split(','))) for s in sys.argv[2:]]
for h,e in hs:
    X=sp.Poly(sum(v*U**k for k,v in enumerate(h)),U)
    for row in ((0,1),(2,3)):
        xi=(M[row[1]],{k:-v for k,v in M[row[0]].items()})
        if not topoly(xi[0]).is_zero or not topoly(xi[1]).is_zero: break
    for g in gs:
        A=rho(g)
        w=(padd(pmul(A[0],xi[0]),pmul(A[1],xi[1])),padd(pmul(A[2],xi[0]),pmul(A[3],xi[1])))
        det=padd(pmul(w[0],xi[1]),pmul(w[1],xi[0]),-1)
        r=sp.rem(topoly(det),X)
        # twisted test
        a,b,cc,d=E; Ai=(a-1,b,cc,d-1); adj=(d-1,-b,-cc,a-1)
        q=imul(imul(Ai,g),adj); integ=all(t%(m*m)==0 for t in q)
        print('half',h[:6],'g',g,'xi-stable exactly:',r.is_zero,'R g R^-1 integral:',integ)
