exec(open('/tmp/adn/ideal.py').read().split("\nif __name__")[0])
import subprocess,sys
w=(1,9,11,2,2); m=28; NM=sys.argv[1]
ls=["%d %d %d %d %d %d\n"%(r,m,*Eof(w[r:]+w[:r])) for r in range(5)]
ps=[subprocess.Popen(['/tmp/adn/s',NM],stdin=subprocess.PIPE,stdout=open('/tmp/adn/deep%d.txt'%i,'w'),text=True) for i in (0,1)]
for i,p in enumerate(ps): p.stdin.write(''.join(ls[i::2])); p.stdin.close()
for p in ps: p.wait()
