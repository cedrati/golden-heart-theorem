exec(open('/tmp/agents/S/lam.py').read().split("\nif __name__")[0])
exec("\n".join(open("/tmp/agents/S/halfx.py").read().split("\nif __name__")[0].split("\n")[1:]))
import sys
def topoly(d):
    if not d: return sp.Poly(0,U),0
    lo=min(d); return sp.Poly(sum(vv*U**(k-lo) for k,vv in d.items()),U),lo
def analyse(E,m,c,hidx):
    c0,hs=halves_of(E); h=hs[hidx][0]
    X=sp.Poly(sum(vv*U**k for k,vv in enumerate(h)),U)
    M=Mof(E); v=vec(*c)
    Mv=[padd(pmul(M[0],v[0]),pmul(M[1],v[1])),padd(pmul(M[2],v[0]),pmul(M[3],v[1]))]
    e,N=c; p=((E[0]-1)*e+E[1]*N)//m; q=(E[2]*e+(E[3]-1)*N)//m
    if q<0: p,q=-p,-q
    vr=vec(p,q)
    w=[]
    for x in Mv:
        P,lo=topoly(x); Q,r=sp.div(P,X); assert r.is_zero
        w.append((Q,lo))
    # cross det w x vr (as Laurent): w0*vr1 - w1*vr0
    def L2P(d): return topoly(d)
    a0,l0=L2P(vr[0]); a1,l1=L2P(vr[1])
    W0,lw0=w[0]; W1,lw1=w[1]
    off=-min(lw0+l1,lw1+l0); cr = W0.as_expr()*a1.as_expr()*U**(lw0+l1+off) - W1.as_expr()*a0.as_expr()*U**(lw1+l0+off)
    cr=sp.Poly(sp.expand(cr),U)
    g=sp.gcd(W0,W1)
    return {'Rc':(p,q),'deg w':(W0.degree(),W1.degree()),'gcd(w)':g.as_expr(),'cross zero':cr.is_zero,
            'cross factors':None if cr.is_zero else [(f.degree(),e) for f,e in sp.factor_list(cr)[1]]}
if __name__=='__main__':
    print(analyse((-575,-232,-518,-209),28,(-1137,6229),1))
