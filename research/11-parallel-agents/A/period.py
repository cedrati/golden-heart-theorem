exec(open('/tmp/agents/A/padic.py').read())
import sys
p=7;k=int(sys.argv[1])
E,N,hs=setup(28,(1,9,11,2,2))
h=hs[0]; P=p**k
th=hensel_root(h,p,k,1)[0]; u=sqrt_mod(th,p,k,1)
print('theta',th,'u',u)
rng=random.Random(1)
for j in range(1,k+2):
    D={};bad=0
    for _ in range(int(sys.argv[2])):
        a=rng.randrange(-10**6,10**6); b=rng.randrange(1,10**6)
        if gcd(a,b)!=1: continue
        key=(a%(p**j),b%(p**j)); val=proj(vcmod(a,b,u,P),P,p)
        if key in D and D[key]!=val: bad+=1
        D.setdefault(key,val)
    print('j',j,'conflicts',bad,'keys',len(D))
