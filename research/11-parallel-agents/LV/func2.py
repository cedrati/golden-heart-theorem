import collections,sys
L=[tuple(map(int,l.split())) for l in open(sys.argv[1])]
L=[(n,Y,d//240) for n,Y,d in L]
def test(q,qp,useY=True):
    M=collections.defaultdict(set)
    for n,Y,k in L:
        key=(n%qp, Y%qp if useY else 0)
        M[key].add(k%q)
    amb=sum(len(v)>1 for v in M.values())
    return amb,len(M)
for q,qp in [(2,2),(2,4),(2,8),(2,16),(4,8),(4,16),(4,32),(8,16),(8,32),(8,64),(16,64),(3,3),(3,9),(3,27),(5,5),(5,25),(11,11),(13,13),(7,7),(49,49)]:
    print(q,qp,test(q,qp),test(q,qp,False))
