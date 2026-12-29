import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
import pickle
D=pickle.load(open(_os.path.join(RES,'10-first-seeds/data/cert.pkl'),'rb')); X=pickle.load(open(_os.path.join(RES,'10-first-seeds/data/cert4.pkl'),'rb'))
late={(28,(1,9,11,2,2)),(28,(1,2,2,11,9))}
o=["# All 1309 classes for a-b from 1 to 34. hW is conjugate to minus the product of the matrices (c,1;1,0), c in the word.",
"# status: GIVES = coincidences were found; OPEN = passes both conditions, none found yet; NONE = excluded.",
"# reason: negative t=n/d -> det M < 0 at u+1/u = n/d (|u|=1). zero mod l at t -> det M = 0 and M != 0 mod l where u+1/u = t (t^2-4 is not a square).",
"#         zero mod l at [poly] -> the same at a root q = u^2 of a self-reciprocal irreducible polynomial (coefficients, high to low).",
"#         ideal -> excluded by the comparison of ideals (ideal2.py).","a-b\tword\tstatus\treason"]
from collections import Counter
c=Counter()
for m,w,s,r in D:
    if s=='V': st,re=('OPEN' if (m,w) in late else 'GIVES'),''
    else:
        st='NONE'
        if r and r[0]=='reel': re='negative t=%d/%d'%(r[1],r[2])
        elif r: re='zero mod %d at t=%d'%(r[1],r[2])
        elif X[m,w]: re='zero mod %d at %s'%(X[m,w][1],X[m,w][2])
        else: re='ideal'
    c[(1 if m<27 else 27,st,re.split(' ')[0])]+=1
    o.append("%d\t%s\t%s\t%s"%(m,' '.join(map(str,w)),st,re))
open(_os.path.join(RES,'10-first-seeds/classes.tsv'),'w').write('\n'.join(o)+'\n'); print(c,len(D))
