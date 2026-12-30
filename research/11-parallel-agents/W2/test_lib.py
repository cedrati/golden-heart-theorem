import sys,math; sys.path.insert(0,'.')
from w2lib import *
sys.path.insert(0,'../C'); sys.path.insert(0,'../O')
from common import d2form
for w in (WIT,TW):
    E=Eof(w); keys=set(); bad=0; cnt=0
    for N in range(1,120):
        for e in range(-3*N,3*N):
            if not adm(E,e,N): continue
            n,Y=c2nY(E,(e,N)); keys.add(key_nY(m,abs(n),Y)); a=d2nY(abs(n),Y); b=d2form(E,m,e,N)
            cnt+=1; bad+= abs(a)!=abs(b)
    print(w,'points',cnt,'|d2| differents',bad,'cles',keys)
