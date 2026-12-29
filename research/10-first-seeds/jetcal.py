import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
exec(open(_os.path.join(RES,'10-first-seeds/jet.py')).read().split("\nif __name__")[0])
L=[x.rstrip('\n').split('\t') for x in open(_os.path.join(RES,'10-first-seeds/classes.tsv')) if not x.startswith('#')][1:]
import random
import sys
# the three runs of data/jet_calibration.txt:
#   python3 jetcal.py sterile7   (classes with a-b = 7 or 14 that give nothing, first 10)
#   python3 jetcal.py gives      (classes with a-b = 7, 14, 21 or 28 that give coincidences)
#   python3 jetcal.py sterile28  (one class in eight among those with a-b = 28 that give nothing)
mode=sys.argv[1] if len(sys.argv)>1 else 'sterile7'
if mode=='sterile7': sel=[(int(m),tuple(map(int,w.split())),s,r) for m,w,s,r in L if m in ('7','14') and s=='NONE'][:10]
elif mode=='gives': sel=[(int(m),tuple(map(int,w.split())),s,r) for m,w,s,r in L if m in ('7','14','21','28') and s=='GIVES']
else: sel=[(int(m),tuple(map(int,w.split())),s,r) for m,w,s,r in L if m=='28' and s=='NONE'][::8]
c=Counter()
for m,w,s,r in sel:
    E=Eof(w)
    try: G=gammaR(E,m); ok,n=test(E,m,7,2,G)
    except Exception as e: print('err',m,w,e); continue
    c[(r.split(' ')[0],ok)]+=1; print(m,w,r,'ok' if ok else 'EXCLU',n,flush=True)
print(c)
