import sys,math; sys.path.insert(0,'../C'); sys.path.insert(0,'../O')
from lib import Eof, Mof, Dc, cprime, cf, readtsv, BASE
from fastd2 import D2
from common import canon, act
from strip import strip
def mval(E):
    d=(E[0]-1)*(E[3]-1)-E[1]*E[2]; m=math.isqrt(abs(d)); assert m*m==abs(d); return m
def adm(E,m,e,N):
    if N==0: return False   # skip infinity in d2 code
    p=(E[0]-1)*e+E[1]*N; q=E[2]*e+(E[3]-1)*N
    return math.gcd(e,N)==1 and p%m==0 and q%m==0 and math.gcd(p,q)==m
def analyse(w, exact=False):
    E=Eof(w); m=mval(E); d=D2(E,m); M=None
    verts,_,_=strip(E)
    vk=set(canon(E,*v) if v[1]!=0 else v for v in verts)
    res=[]
    for v in verts:
        if not adm(E,m,*v): 
            # handle infinity / c'=inf separately
            continue
        cp=cprime(E,m,*v)
        val=d(*v)
        rec=dict(c=v,cp=cp,d2=val)
        cpk = canon(E,*cp) if cp[1]!=0 else cp
        rec['cp_in_strip']= cpk in vk
        if val==0 or exact:
            if M is None: M=Mof(E)
            D,_=Dc(E,m,M,*v); rec['D0']=D.iszero()
        res.append(rec)
    return E,m,verts,res
if __name__=='__main__':
    rows=readtsv(BASE+'coincidences.tsv')
    tot=0; hit=0; hit2=0
    out=open('census_strip.tsv','w'); out.write('m\tword\tnverts\tnadm\tnsoil_strip\tnsoil_both\texample\n')
    for r in rows:
        m0=int(r[0]); w=tuple(map(int,r[1].split()))
        E,m,verts,res=analyse(w)
        so=[x for x in res if x['d2']==0 and x.get('D0')]
        both=[x for x in so if x['cp_in_strip']]
        tot+=1; hit+= bool(so); hit2+=bool(both)
        ex=';'.join(f"{x['c'][0]}/{x['c'][1]}->{x['cp'][0]}/{x['cp'][1]}" for x in so[:3])
        out.write(f"{m}\t{r[1]}\t{len(verts)}\t{len(res)}\t{len(so)}\t{len(both)}\t{ex}\n")
        if not so: print('NO strip soil', m, w, len(verts), len(res))
    print('classes',tot,'with strip soil',hit,'with c and c\' in strip',hit2)
