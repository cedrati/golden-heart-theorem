from pumpcore import *
import random, collections
random.seed(3)
L=[tuple(map(int,l.split())) for l in open('../S2/small_1-9-11-2-2_100000000000.txt')]
rot=lambda w:[w[i:]+w[:i] for i in range(len(w))]
Vs=rot([1,1,10,1])
def op_P(v,mu): return [v[i+2]-mu*v[i+1]+v[i] for i in range(len(v)-2)]
def op_D(v): return [v[i+1]-v[i] for i in range(len(v)-1)]
st=collections.Counter(); al=collections.Counter()
def test(gw,G1,tag):
    vals,G2,ng=seq(gw,G1,9)
    mu=(G1[0]+G1[3])**2-2
    a=op_P(op_D(op_D(vals)),mu)   # tue alpha j + p lam^2j + p' lam^-2j
    b=op_P(op_D(vals),mu)          # tue p,p' et constante -> reste alpha
    st[(tag,'sans j*lam^2j' if all(x==0 for x in a) else 'avec j*lam',
        'alpha=0' if len(set(b))==1 and b[0]==0 else 'alpha!=0' if len(set(b))==1 else '?')]+=1
for (n,Y,dd) in random.sample(L,300):
    u=cf(Y,n); R=Mw(u); D=det(R); gw=(R[0],R[1]*D,R[2],R[3]*D); s=Fr(rofg(gw),m)
    for i in range(1,len(u)+1):
        for V in Vs:
            G1=mul(mul(Mw(u[:i]),Mw(V)),inv(Mw(u[:i])))
            if G2of(G1,s) is None: continue
            test(gw,G1,'insertion')
    # G1 aleatoire dans Gamma_s
    U=I
    for _ in range(random.randrange(2,4)): U=mul(U,random.choice([(1,196,0,1),(1,0,196,1),(1,-196,0,1),(1,0,-196,1)]))
    G1=tuple(int(x) for x in mulF(mulF(Ts(s),U),Ts(-s)))
    if abs(G1[0]+G1[3])>2: test(gw,G1,'aleatoire')
for k,v in sorted(st.items()): print(k,v)
