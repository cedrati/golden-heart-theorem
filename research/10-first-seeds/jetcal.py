import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
exec(open(_os.path.join(RES,'10-first-seeds/jet.py')).read().split("\nif __name__")[0])
L=[x.rstrip('\n').split('\t') for x in open(_os.path.join(RES,'10-first-seeds/classes.tsv')) if not x.startswith('#')][1:]
import random
sel=[(int(m),tuple(map(int,w.split())),s,r) for m,w,s,r in L if m=='28' and s=='NONE'][::8]
c=Counter()
for m,w,s,r in sel:
    E=Eof(w)
    try: G=gammaR(E,m); ok,n=test(E,m,7,2,G)
    except Exception as e: print('err',m,w,e); continue
    c[(r.split(' ')[0],ok)]+=1; print(m,w,r,'ok' if ok else 'EXCLU',n,flush=True)
print(c)
