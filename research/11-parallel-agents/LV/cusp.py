import sys,os,math
sys.path.insert(0,'../O')
from fastd2 import D2
E=(-575,-232,-518,-209); m=28; d=D2(E,m)
def adm(e,N):
    p=(E[0]-1)*e+E[1]*N; q=E[2]*e+(E[3]-1)*N
    return math.gcd(e,N)==1 and p%m==0 and q%m==0 and math.gcd(p,q)==m
def nf(e,N):
    g=math.gcd(e,N); e//=g;N//=g
    return (-e,-N) if N<0 or (N==0 and e<0) else (e,N)
# some admissible points
pts=[(e,N) for N in range(1,60) for e in range(-60,60) if adm(e,N)][:6]
print(pts)
res=[]
for b in range(1,25):
  for a in range(-25,26):
    if math.gcd(a,b)!=1: continue
    for h in (1,2,4,7,14,28):
      ok=True; coefs=[]
      for (e,N) in pts[:3]:
        t=e*b-N*a
        vals=[]
        for k in range(4):
          f=nf(e+k*h*t*a,N+k*h*t*b)
          if not adm(*f): ok=False;break
          vals.append(d(*f))
        if not ok: break
        # quadratic fit (signs may flip: use as is)
        A2=(vals[2]-2*vals[1]+vals[0]); A3=vals[3]-3*vals[2]+3*vals[1]-vals[0]
        coefs.append((A2//2, A3, t))
      if ok:
        res.append(((a,b),h,coefs)); break
for r in res[:80]:
    (a,b),h,c=r
    lead=[x[0]/(h*h*x[2]**2) if x[2] else None for x in c]
    print((a,b),h,adm(a,b),[x[1] for x in c],lead)
