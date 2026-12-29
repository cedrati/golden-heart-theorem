"""Pour les 1309 classes : m, trE, D, forme de E, classe dans Cl(D_E), ordre, genre."""
from flib import *
from collections import defaultdict
rows=readtsv(os.path.join(BASE,'classes.tsv'))
out=open(os.path.join(HERE,'f1_census.tsv'),'w')
out.write('m\tword\tstatus\tcontent\tD_E\th\tcyc\tcoords\torder\tgenus\tcanon\n')
bym=defaultdict(list)
for r in rows:
    m=int(r[0]); w=tuple(int(x) for x in r[1].split()); st=r[2]
    E=Eof(w); tr=E[0]+E[3]; det=E[0]*E[3]-E[1]*E[2]
    assert det==-1 and tr==-m*m, (w,tr,det)
    f,g=formE(E); DE=f[1]**2-4*f[0]*f[2]; assert DE*g*g==m**4+4
    cyc,gens,table=group(DE); v=coords(f,DE)
    rec=(m,w,st,g,DE,len(table),cyc,v,order(v,cyc),genus(v,cyc),canon(*f))
    bym[m].append(rec)
    out.write('\t'.join(str(x) for x in rec)+'\n')
out.close()
for m in sorted(bym):
    L=bym[m]; r0=L[0]
    print('m',m,'D_E',r0[4],'content',set(x[3] for x in L),'h',r0[5],'cyc',r0[6],'#words',len(L),
          'GIVES',sum(x[2]=='GIVES' for x in L),'OPEN',sum(x[2]=='OPEN' for x in L))
