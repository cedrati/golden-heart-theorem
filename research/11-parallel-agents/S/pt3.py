exec(open('/tmp/agents/S/ptest2.py').read().split("i=int(sys.argv[1])")[0])
import time
i=108; _,m,w,st,E=idx[i]; E=ast.literal_eval(E); m=int(m)
t=time.time()
e,N=sols[i][1]
ints=[k for k in range(1,800) if inG.__code__ and (lambda p: not any(t%(m*m) for t in imul(imul((E[0]-1,E[1],E[2],E[3]-1),p),(E[3]-1,-E[1],-E[2],E[0]-1))))(par(e,N,k))]
print(e,N,ints[:20],time.time()-t)
t=time.time(); print(inG(E,m,par(e,N,ints[0])), time.time()-t)
