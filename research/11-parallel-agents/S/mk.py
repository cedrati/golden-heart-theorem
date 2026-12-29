import os,sys
cwd=os.getcwd()
exec(open('/tmp/adn/ideal.py').read().split("\nif __name__")[0])
os.chdir(cwd)
import csv
rows=[l.rstrip('\n').split('\t') for l in open('/home/claude/golden-heart-theorem/research/10-first-seeds/classes.tsv') if l[0].isdigit()]
out=open('in_all.txt','w'); idx=open('idx.txt','w')
i=0
for m,w,st,*_ in rows:
    m=int(m)
    if st=='NONE': continue
    w=tuple(map(int,w.split()))
    E=Eof(w)
    out.write("%d %d %d %d %d %d\n"%(i,m,*E)); idx.write("%d\t%d\t%s\t%s\t%s\n"%(i,m,' '.join(map(str,w)),st,E)); i+=1
