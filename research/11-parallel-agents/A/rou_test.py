exec(open('/tmp/agents/A/rou.py').read())
import sys
mm_list=[3,4,5,6,8,10,1,2]
def test(m,w,NM):
    E,N,hs=setup(m,w); C=cands(E,m,NM); res={}
    for mm in mm_list:
        u=ring(mm); S,T=mats(u); M=Mat_at(E,u)
        for ih,h in enumerate(hs):
            xb=xbar_at(h,u); ok=0
            for (c,cp) in C:
                v=vc(*c,S,T); vp=vc(*cp,S,T)
                X=[M[0][0]*v[0]+M[0][1]*v[1],M[1][0]*v[0]+M[1][1]*v[1]]
                Y=[xb*vp[0],xb*vp[1]]
                if unitratio(X,Y,u,mm): ok+=1
            res[(mm,ih)]=ok
    return len(C),res
if __name__=='__main__':
    m=int(sys.argv[1]); NM=int(sys.argv[2])
    for w in sys.argv[3:]: print(w,test(m,tuple(map(int,w.split(','))),NM),flush=True)
