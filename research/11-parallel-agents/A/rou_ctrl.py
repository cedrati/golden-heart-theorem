exec(open('/tmp/agents/A/rou.py').read())
E,N,hs=setup(28,(1,9,11,2,2)); C=cands(E,28,30)
for mm in [3,4,5,6,8,10]:
    u=ring(mm); S,T=mats(u); M=Mat_at(E,u)
    for ih,h in enumerate(hs):
        xb=xbar_at(h,u); ok=0
        for i,(c,cp) in enumerate(C):
            v=vc(*c,S,T); vp=vc(*C[(i+1)%len(C)][1],S,T)
            X=[M[0][0]*v[0]+M[0][1]*v[1],M[1][0]*v[0]+M[1][1]*v[1]]
            if unitratio(X,[xb*vp[0],xb*vp[1]],u,mm): ok+=1
        print(mm,ih,ok,len(C),'xbar(z)=',xb,'detM=',M[0][0]*M[1][1]-M[0][1]*M[1][0])
