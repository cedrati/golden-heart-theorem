import sys; exec(open('adn.py').read().split("if __name__")[0])
from multiprocessing import Pool
def one(a):
    m,k,E,NM=a; n=norm(F(E)); 
    w,tr=cusp_search(E,m,NM if n is None else NM*6); return m,k,E,(n if n!='zero' else [('zero',0)]),w,tr
if __name__=='__main__':
    lo,hi,NM=map(int,sys.argv[1:4]); out=[]
    with Pool(2) as p:
        for m in range(lo,hi+1):
            D=classes(m); r=p.map(one,[(m,k,E,NM) for k,E in D.items()],chunksize=4); out+=r
            c=Counter((x[3] is not None,x[4] is not None) for x in r); print('m',m,'classes',len(r),'OO',c[1,1],'norme sans germe',c[1,0],'germe sans norme',c[0,1],'ni',c[0,0],'| essais min (norme,rien)',min([x[5] for x in r if x[3] is not None and x[4] is None],default='-'),flush=True)
            for x in r:
                if (x[3] is not None)!=(x[4] is not None): print('   ',x[1],x[3],x[4])
            pickle.dump(out,open('out_%d.pkl'%lo,'wb'))
