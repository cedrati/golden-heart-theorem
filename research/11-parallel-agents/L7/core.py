from sim import *
p_,q_,r_,s_=Rh
k=rs(u,ui)
def Fx(p,q,r,s,v0,v1,w0,w1):
    A=ra(rm(rs(ra(rm(p,k),q),I),v0), rm(rs(p,rm(q,k)),v1))
    B=ra(rm(ra(rm(r,k),s),v0), rm(rs(rs(r,rm(s,k)),I),v1))
    return rs(rm(A,w1),rm(B,w0))
def vs(a,b,c,d): return ((a,(b+c)%7,(d-a)%7),(c,(d-a)%7,(-b-c)%7))
E7=[x%7 for x in E]
ok=0; bad=0; vals={}
for a in range(7):
 for c in range(7):
  if ((E7[0]-1)*a+E7[1]*c)%7 or (E7[2]*a+(E7[3]-1)*c)%7: continue
  for b in range(7):
   for d in range(7):
    if (a*d-b*c)%7!=1: continue
    for a2 in range(7):
     for c2 in range(7):
      if ((E7[0]+1)*a2+E7[1]*c2)%7 or (E7[2]*a2+(E7[3]+1)*c2)%7: continue
      for b2 in range(7):
       for d2 in range(7):
        if (a2*d2-b2*c2)%7!=1: continue
        v=vs(a,b,c,d); w=vs(a2,b2,c2,d2)
        F=Fx(p_,q_,r_,s_,v[0],v[1],w[0],w[1])
        n=(a2*c-c2*a)%7
        if F[0]==0 and F[1]==0 and (F[2]*n-(2-4*n*n))%7==0: ok+=1
        else: bad+=1
print("ok",ok,"bad",bad)
M0=[(p_[0]*k[0]+q_[0]-1)%7,(p_[0]-q_[0]*k[0])%7,(r_[0]*k[0]+s_[0])%7,(r_[0]-s_[0]*k[0]-1)%7]
print("M0",M0,"E-1 mod7",[(E7[0]-1)%7,E7[1],E7[2],(E7[3]-1)%7])
