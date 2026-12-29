import sys,ast,random
exec(open('/tmp/agents/S/stab.py').read().split("\nif __name__=='__main__'")[0])
idx=[l.rstrip('\n').split('\t') for l in open('/tmp/agents/S/idx.txt')]
i=int(sys.argv[1]); E=ast.literal_eval(idx[i][4]); m=int(idx[i][1])
c,hs=halves_of(E)
p=(1<<61)-1; random.seed(3)
while True:
    p=sympy.nextprime(p+random.randrange(1,10**6))
    R=[polymod_roots(list(h),p) for h,e in hs]
    if all(len(r)>=2 for r in R): break
tw.PR=p
vals=[]
for (h,e),r in zip(hs,R):
    for r0 in r[:2]:
        Rp=tw.Rep(r0); M=tw.Mmat(Rp,E)
        k=(M[1],(-M[0])%p) if (M[0]%p or M[1]%p) else (M[3],(-M[2])%p)
        vals+= [r0,k[0],k[1]]
print(p,len(hs),' '.join(map(str,vals)))
print(i,m,*E)
