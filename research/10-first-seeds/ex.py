import os as _os; RES=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
import pickle,subprocess,sys
sys.path[:0]=[_os.path.join(RES,'10-first-seeds')]; exec(open('adn.py').read().split("if __name__")[0])
o=pickle.load(open('out_10.pkl','rb')); mode=sys.argv[1]; NM=sys.argv[2]
sel=[x for x in o if (x[3] is not None and x[4] is None)] if mode=='bad' else [x for x in o if x[4] is not None]
inp='';n=0;own=[]
for i,x in enumerate(sel):
    w=x[1][2]; L=len(w)
    for r in range(L):
        E=(1,0,0,1)
        for q in w[r:]+w[:r]: E=im(E,(q,1,1,0))
        E=tuple(-t for t in E); assert ecls(E)==x[1]
        inp+="%d %d %d %d %d %d\n"%(len(own),x[0],*E); own.append(i)
r=subprocess.run(['s',NM],input=inp,capture_output=True,text=True).stdout.split('\n')[:-1]
res={}
for l in r:
    a=list(map(int,l.split())); i=own[a[0]]; res.setdefault(i,[]).append(a[1:])
for i,x in enumerate(sel):
    f=[z for z in res[i] if z[1]>=0]
    if mode=='bad': print(x[0],x[1][2],'GERME' if f else 'rien',f[:1],'essais',sum(z[2] for z in res[i]))
    elif not f: print('perdu',x[:3])
print(mode,len(sel),'germes',sum(any(z[1]>=0 for z in res[i]) for i in range(len(sel))))
