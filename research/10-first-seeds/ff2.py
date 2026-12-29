import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
exec(open(_os.path.join(RES,'10-first-seeds/ff.py')).read().split("\nif __name__")[0])
L=[x.rstrip('\n').split('\t') for x in open(_os.path.join(RES,'10-first-seeds/classes.tsv')) if not x.startswith('#')][1:]
sel=[(int(m),tuple(map(int,w.split())),s,r) for m,w,s,r in L if s=='OPEN' or r=='ideal'][:6]+[(int(m),tuple(map(int,w.split())),s,r) for m,w,s,r in L if r.startswith('negative') and int(m)==28][:2]
for m,w,s,r in sel:
    E=Eof(w); G=gammaR(E,m); res=[];sz=[]
    for l in (7,11,13,17,19):
        for u in range(2,l-1):
            d=(u-pow(u,l-2,l))%l
            if d==0 or (d*d+1)%l==0: continue
            ok,n,mu=test(E,m,l,u,G); sz.append((l,n,(l+1)**2))
            if not ok: res.append((l,u))
    print(s,r,m,w,'obstr',res[:4],len(res),'taille orbites',sz[:3],flush=True)
