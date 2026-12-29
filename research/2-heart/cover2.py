import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
# couverture des classes restantes (memes conventions que cover.py) par la classe E
import io,sys,contextlib
sys.path.insert(0,_os.path.join(RES,'1-slope-and-core')); import os
here=os.getcwd(); os.chdir(_os.path.join(RES,'1-slope-and-core'))
with contextlib.redirect_stdout(io.StringIO()):
    src=open('cover.py').read(); ns={}; exec(src,ns)
os.chdir(here)
from cls import E_of,cyc
from collections import Counter
cls,fam=ns['cls'],ns['fam']
tor=lambda m,w: w==min(((1,m-1,m-1)*2)[i:i+3] for i in range(3))
for lim in (3000,30000):
    tot=Counter(); left=Counter()
    for q,(m,a) in cls.items():
        if q[0]>=lim: continue
        w=cyc(E_of(a,a-m,q[0]))[1]; t='coeur F3 torique' if tor(m,w) else 'm=%d %s'%(m,w)
        tot[t]+=1; 
        if q not in fam: left[t]+=1
        else: tot[('deja',fam[q],t)]+=1
    print('s<',lim,'classes',sum(v for k,v in tot.items() if isinstance(k,str))); 
    for k,v in tot.items(): print('   total',k,v)
    print('   restantes apres F1-F9',sum(left.values()),dict(left))
