exec(open('/tmp/agents/A/padic.py').read())
import sys, itertools
def ev_dict_mod(d,u,P):
    ui=pow(u,-1,P); s=0
    for k,c in d.items(): s+= c*(pow(u,k,P) if k>=0 else pow(ui,-k,P))
    return s%P
def hval_mod(h,t,P):  # h pari poly in q evaluated at q=t
    return int(pari.lift(pari.subst(h,'q',pari.Mod(t,P))))
def vcu(a,b,u,P):  # v_c in u-world mod P
    return vcmod(a,b,u,P)
def mulv(A,v,P): return ((A[0][0]*v[0]+A[0][1]*v[1])%P,(A[1][0]*v[0]+A[1][1]*v[1])%P)
def lifts(E,m,p,j,count=1):
    """yield representative primitive (a,b) for each primitive residue mod p^j, such that c' integral primitive"""
    P=p**j
    for a0 in range(P):
        for b0 in range(P):
            if a0%p==0 and b0%p==0: continue
            got=0
            for t in range(0,4000):
                a=a0+P*(t%60); b=b0+P*(t//60+1)
                if gcd(a,b)!=1: continue
                x=(E[0]-1)*a+E[1]*b; y=E[2]*a+(E[3]-1)*b
                if x%m or y%m or gcd(x,y)!=m: continue
                yield (a0,b0),(a,b),(x//m,y//m); got+=1
                if got>=count: break
