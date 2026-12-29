import sys,collections,math
for f in sys.argv[1:]:
    L=[tuple(map(int,l.split())) for l in open(f) if l.strip()]
    g=0
    for n,Y,d in L: g=math.gcd(g,d)
    c=collections.Counter(d//240 for n,Y,d in L if d%240==0)
    nd=sum(1 for n,Y,d in L if d%240)
    print(f, len(L), 'gcd',g,'non240',nd)
    ks=sorted(c,key=lambda k:(abs(k),k))
    print(' ', [(k,c[k]) for k in ks[:60]])
