exec(open('/tmp/agents/S/lam.py').read().split("if __name__")[0])
import sympy as sp
U=sp.symbols('u')
def palin(E):
    X=mm(rho(imul(E,W)),K0); tr=padd(X[0],X[3])
    d2={2:1,0:-2,-2:1}
    return padd({k:-v for k,v in d2.items()},tr,-1)
def halves_of(E):
    P=palin(E); lo=min(P)
    f=sp.Poly(sum(v*U**(k-lo) for k,v in P.items()),U)
    c,L=sp.factor_list(f)
    return c,[(tuple(q.all_coeffs()[::-1]),e) for q,e in L]
if __name__=='__main__':
    idx=[l.rstrip('\n').split('\t') for l in open('/tmp/agents/S/idx.txt')]
    for i in map(int,sys.argv[1:]):
        E=ast.literal_eval(idx[i][4]); print(i,idx[i][2],halves_of(E))
