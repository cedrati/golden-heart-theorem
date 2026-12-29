import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
exec(open(_os.path.join(RES,'10-first-seeds/ff.py')).read().split("\nif __name__")[0])
import random,time
L=[x.rstrip('\n').split('\t') for x in open(_os.path.join(RES,'10-first-seeds/classes.tsv')) if not x.startswith('#')][1:]
sel=[(int(m),tuple(map(int,w.split())),s,r) for m,w,s,r in L if (s=='OPEN' and w.startswith('1 9')) or (r=='ideal' and m in ('18','22'))][:3]
for m,w,s,r in sel:
    E=Eof(w); G=gammaR(E,m); t=time.time(); out=[]
    for l in (53,59,61,67,71):
        us=[u for u in range(2,l-1) if (u-pow(u,l-2,l))%l and ((u-pow(u,l-2,l))**2+1)%l][:3]
        for u in us:
            ok,n,mu=test(E,m,l,u,G); out.append((l,u,ok,n))
    print(s,r,m,w,[(l,u,n) for l,u,ok,n in out if not ok],'tailles',[(l,n) for l,u,ok,n in out][::3],round(time.time()-t),flush=True)
