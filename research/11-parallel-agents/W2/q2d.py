# Q2d : pour divers tau, classes (dans Cl(153665) = Z/22 x Z/2) des X admettant G entier de trace 34 avec tr(XG)=tau,
# comparees a la prediction "C^2 = classe d'un ideal de norme |det Gram|/carre", det Gram = 153665*288 - ((tau+13328)/2)^2.
import sys,math,itertools,subprocess,collections; sys.path.insert(0,'.')
from w2lib import *
import cypari2; pari=cypari2.Pari(); pari.allocatemem(10**9)
from sympy import factorint
pari('K=bnfinit(x^2-153665,1)')
def clform(a,b,c):
    g=math.gcd(a,b,c); a//=g;b//=g;c//=g
    v=pari('bnfisprincipal(K,idealhnf(K,%d,(-(%d)+x)/2),0)'%(abs(a),b)); v=(int(v[0]),int(v[1]))
    if a<0: pass
    return v,g
cyc=[(2,16),(4,8),(1,32),(1,1,4,3),(1,1,1,10),(1,1,3,4),(1,2,1,7),(1,1,1,1,1,3)]
taus=[int(t) for t in sys.argv[1:]] or [44,-44]
for tau in taus:
    gd=153665*288-((tau+13328)//2)**2
    res=collections.Counter()
    for c in cyc:
        G=Mw(c)
        o=subprocess.run(['./q2b',*map(str,G),str(tau),'300000'],capture_output=True,text=True).stdout.split('\n')
        for l in o:
            if not l: continue
            x,y,z,w=map(int,l.split())
            v,g=clform(z,w-x,-y); res[(c,v,g)]+=1
    print('tau',tau,'det Gram',gd,factorint(gd))
    print('   classes de X (cycle de G, classe, contenu):',sorted(res))
