# Q2c : classes d'ideaux de Q(sqrt 153665) (cypari2) : temoin, jumelles, et premiers des invariants de pompe.
import cypari2; pari=cypari2.Pari(); pari.allocatemem(2*10**9)
D=153665
K=pari('K=bnfinit(x^2-%d,1)'%D)
print('Cl =',pari('K.cyc'),' h =',pari('K.no'),' norme unite fond. =',pari('norm(K.fu[1])'))
def cl(a,b): return pari('bnfisprincipal(K,idealhnf(K,%d,(-(%d)+x)/2),0)'%(abs(a),b))
print('temoin  [-226,321,56]  ->',cl(-226,321))
print('jumelles[-259,183,116] ->',cl(-259,183))
print('miroir (forme opposee [259,183,-116] ~ inverse) ->',cl(259,183))
for p in [2,3,5,7,11,13,37,73,79,181,269,401,421,2281,1987,23,83]:
    print(p, pari('my(P=idealprimedec(K,%d));vector(#P,i,[P[i].e,P[i].f,bnfisprincipal(K,P[i],0)])'%p))
