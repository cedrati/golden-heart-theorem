# fractions continues des representants canoniques d'orbites de petit |d2|, de c et c'
import pickle,math,sys
E=(-575,-232,-518,-209); m=28; A=(E[0]-1,E[1],E[2],E[3]-1)
def cf(e,N):
    out=[]
    while N:
        q=e//N; out.append(q); e,N=N,e-q*N
    return out
src=sys.argv[1] if len(sys.argv)>1 else 'scan_300_0.pkl'
lim=int(sys.argv[2]) if len(sys.argv)>2 else 4800
S=[]
for f in src.split(','): S+=pickle.load(open(f,'rb'))['small']
S.sort()
for a,v,e,N,Qn in S:
    if a>lim: break
    p=(A[0]*e+A[1]*N)//m; q=(A[2]*e+A[3]*N)//m
    if q<0: p,q=-p,-q
    print(a//240, v//240, '%d/%d'%(e,N), 'x=%.5f'%(e/N), 'n=',Qn, 'cf(c)=',cf(e,N),' c\'=%d/%d'%(p,q),'cf=',cf(p,q))
