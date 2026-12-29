exec(open('/tmp/agents/A/which.py').read().split("if __name__")[0])
q=pari('q')
G=pari.matrix(2,2,[q-1,q,-1,q-1])
def sig(f): return pari.subst(f,'q',1/q)
def Nmat(N): return pari.matrix(2,2,[N[0][0],N[0][1],N[1][0],N[1][1]])
# check quantum identity on some c
if __name__=='__main__':
    for c in [(3,5),(7,2),(-11,13),(1,0),(0,1)]:
        a,b,s=wvec(*c); w=pari.matrix(2,1,[a,b]); ws=pari.matrix(2,1,[sig(a),sig(b)])
        print(c, pari.simplify((ws.mattranspose()*G*w)[0,0]))
    E,N,hs=setup(28,(1,9,11,2,2)); Nm=Nmat(N); Ns=pari.matrix(2,2,[sig(t) for t in (N[0][0],N[0][1],N[1][0],N[1][1])])
    print(pari.simplify(Ns.mattranspose()*G*Nm - (N[0][0]*N[1][1]-N[0][1]*N[1][0])*G))
