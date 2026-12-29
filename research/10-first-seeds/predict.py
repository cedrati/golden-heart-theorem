import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
import re
src=open(_os.path.join(RES,'10-first-seeds/ideal2.py')).read().split("\nif __name__")[0]
# light version: only the ideal test
i=src.index("        # kernel of N mod y"); j=src.index("        res.append((n,'|R/IM|'")
src=src[:i]+"        res.append('ideal ok' if okA else 'non')\n    return res\n"
src=src.replace("for sh in range(-n,1):","for sh in (0,):")
exec(src)
import subprocess,sys
from multiprocessing import Pool
info=None
exec(open(_os.path.join(RES,'10-first-seeds/halves.py')).read().split("def info(m,E):")[0].split("o=pickle")[0]) if False else None
t=open(_os.path.join(RES,'10-first-seeds/halves.py')).read(); exec("def info(m,E):"+t.split("def info(m,E):")[1].split("\nG=[]")[0])
def one(a):
    m,k,E=a
    if norm(F(E)) is None: return (m,k[2],'pas norme')
    r=study(m,k[2],info(m,E)); return (m,k[2],'OUI' if any(('ideal ok' in z) for z in r) else 'ideal non')
if __name__=='__main__':
    lo,hi=map(int,sys.argv[1:3]); out=[]
    with Pool(2) as p:
        for m in range(lo,hi+1):
            r=p.map(one,[(m,k,E) for k,E in classes(m).items()],chunksize=4); out+=r; print(m,Counter(x[2] for x in r),flush=True)
            pickle.dump(out,open(_os.path.join(RES,'10-first-seeds/data/pred_%d.pkl')%lo,'wb'))
