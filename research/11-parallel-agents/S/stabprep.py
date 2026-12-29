import sys,ast
exec(open('/tmp/agents/S/stab.py').read().split("\nif __name__=='__main__'")[0])
idx=[l.rstrip('\n').split('\t') for l in open('/tmp/agents/S/idx.txt')]
i=int(sys.argv[1]); E=ast.literal_eval(idx[i][4])
c,hs=halves_of(E)
for j,(h,e) in enumerate(hs):
    p,data=setup(E,h)
    (R1,k1),(R2,k2)=data
    print(j,p,R1.u,R2.u,k1[0],k1[1],k2[0],k2[1])
