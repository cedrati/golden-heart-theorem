from klib import *
for g in [(-1,0,3,-1),(-1,0,5,-1),(-2,-1,5,2),(-1,0,2,-1),(-1,0,4,-1)]:
    print(g, Jw(g).coeffs(), Jw(g).lo(), ' Sig', Sig(g).coeffs(), Sig(g).lo())
